"""고정된 로컬 브랜치의 커밋 근거로 member_01 활동 기록을 갱신한다."""
# csv·datetime·pathlib·re·subprocess는 Python 기본 라이브러리이며,
# 외부 패키지 설치 없이 Git 기록과 M1 파일을 읽어 포트폴리오를 갱신한다.
import csv
from datetime import datetime
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BRANCH = "work/member-01"
PORTFOLIO_DIR = ROOT / "portfolio" / "member_01"
ACTIVITY_LOG_PATH = PORTFOLIO_DIR / "activity_log.csv"
PROJECT_EVIDENCE_PATH = PORTFOLIO_DIR / "project_evidence.md"
README_PATH = PORTFOLIO_DIR / "README.md"
ORIGINAL_CSV_DIR = ROOT / "data" / "original" / "M1_structure" / "csv_xlsx"
ORIGINAL_METADATA_DIR = ROOT / "data" / "original" / "M1_structure" / "metadata"
TABLE_DIR = ROOT / "outputs" / "M1_structure" / "tables"
FIGURE_DIR = ROOT / "outputs" / "M1_structure" / "figures"
REPORT_MATERIALS_PATH = (
    ROOT / "outputs" / "M1_structure" / "reports" / "analysis_report_materials.md"
)
README_START = "<!-- M1 자동생성 시작 -->"
README_END = "<!-- M1 자동생성 끝 -->"
TRACKED_PATHS = (
    "analysis/M1_structure",
    "config/team.json",
    "data/original/M1_structure",
    "data/processed/M1_structure",
    "data/reference/M1_structure",
    "dashboard/pages/M1_structure.py",
    "outputs/M1_structure",
    "portfolio/member_01",
    "scripts/update_member_portfolio.py",
)


def _git_output(*arguments):
    """저장소 루트에서 Git을 실행하고 실패 시 원인을 예외로 알린다."""
    result = subprocess.run(
        ["git", *arguments],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(f"Git 명령을 실행하지 못했습니다 ({' '.join(arguments)}): {detail}")
    return result.stdout.strip()


def update_activity_log():
    """고정 브랜치에서 현재 Git 작성자의 M1 커밋 근거만 기록한다."""
    # 활동 로그는 현재 브랜치와 설정된 작성자 이메일에 맞는 커밋만 기록한다.
    branch = _git_output("rev-parse", "--abbrev-ref", "HEAD")
    if branch != BRANCH:
        raise RuntimeError(
            f"이 스크립트는 {BRANCH} 브랜치에서 실행해야 합니다. 현재 브랜치: {branch}"
        )

    author_email = _git_output("config", "--get", "user.email")
    if not author_email:
        raise RuntimeError(
            "포트폴리오 기록을 갱신하기 전에 git config user.email을 설정하세요."
        )

    log = _git_output(
        "log",
        BRANCH,
        "--no-merges",
        "--date=short",
        "--format=%H%x1f%ad%x1f%ae%x1f%s",
        "--",
        *TRACKED_PATHS,
    )
    rows = []
    for line in log.splitlines():
        commit_hash, author_date, commit_author, subject = line.split("\x1f", 3)
        if commit_author.casefold() != author_email.casefold():
            continue
        if "\r" in subject or "\n" in subject:
            raise ValueError(f"커밋 제목에 줄바꿈 문자가 있습니다: {commit_hash}")
        rows.append((commit_hash, author_date, subject))

    PORTFOLIO_DIR.mkdir(parents=True, exist_ok=True)
    with ACTIVITY_LOG_PATH.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("commit_hash", "author_date", "subject"))
        writer.writerows(rows)
    print(
        f"커밋 근거 {len(rows)}건을 {ACTIVITY_LOG_PATH.relative_to(ROOT)}에 기록했습니다. "
        "공개·커밋 전에 내용을 검토하세요."
    )
    return ACTIVITY_LOG_PATH


def _read_csv_rows(path):
    """UTF-8-SIG CSV를 읽어 사전 행 목록으로 반환한다."""
    if not path.is_file():
        raise FileNotFoundError(f"필요한 결과 파일이 없습니다: {path}")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _read_m1_source_table_ids():
    """M1 원본 CSV와 메타데이터 짝을 확인하고 메타데이터의 표 ID를 읽는다."""
    # CSV와 표별 메타데이터의 파일명이 1:1로 대응하는지 먼저 확인한다.
    csv_stems = {path.stem for path in ORIGINAL_CSV_DIR.glob("*.csv")}
    metadata_paths = sorted(ORIGINAL_METADATA_DIR.glob("*_metadata.txt"))
    metadata_stems = {
        path.name.removesuffix("_metadata.txt") for path in metadata_paths
    }
    if csv_stems != metadata_stems:
        missing_metadata = sorted(csv_stems - metadata_stems)
        missing_csv = sorted(metadata_stems - csv_stems)
        raise ValueError(
            "M1 원본 CSV와 표별 메타데이터가 일치하지 않습니다. "
            f"메타데이터 누락: {missing_metadata}; CSV 누락: {missing_csv}"
        )

    table_ids = []
    for path in metadata_paths:
        content = path.read_text(encoding="utf-8-sig")
        match = re.search(r"DT_14217MBS_\d{3}", content)
        if match is None:
            raise ValueError(f"표 ID를 확인할 수 없는 메타데이터입니다: {path}")
        table_ids.append(match.group(0))
    if len(table_ids) != len(set(table_ids)):
        raise ValueError("M1 표별 메타데이터에 중복된 표 ID가 있습니다.")
    return table_ids


def _escape_markdown(value):
    """표 셀의 구분자와 줄바꿈을 Markdown 문법에 맞게 처리한다."""
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def _build_project_evidence():
    """현재 분석 결과와 커밋 근거만 사용해 프로젝트 증거 문서를 만든다."""
    # 결과 파일을 검증한 다음 확인 가능한 사실만 포트폴리오 문장으로 만든다.
    if not REPORT_MATERIALS_PATH.is_file():
        raise FileNotFoundError(
            f"분석을 먼저 실행해야 합니다: {REPORT_MATERIALS_PATH}"
        )
    source_table_ids = _read_m1_source_table_ids()
    annual_rows = _read_csv_rows(TABLE_DIR / "B1_annual_overview.csv")
    validation_rows = _read_csv_rows(TABLE_DIR / "V_data_validation.csv")
    activity_rows = _read_csv_rows(ACTIVITY_LOG_PATH)

    if len(annual_rows) != 5:
        raise ValueError(
            f"기초통계표는 2020~2024년 5행이어야 합니다: {len(annual_rows)}행"
        )

    processed_files = sorted(
        (ROOT / "data" / "processed" / "M1_structure").glob("*_clean.csv")
    )
    table_files = sorted(TABLE_DIR.glob("*.csv"))
    figure_files = sorted(FIGURE_DIR.glob("F*.png"))
    review_count = sum(
        row.get("status") == "review_note" for row in validation_rows
    )
    first, last = annual_rows[0], annual_rows[-1]

    commit_lines = [
        f"- {row['author_date']} · `{row['commit_hash'][:7]}` · "
        f"{_escape_markdown(row['subject'])}"
        for row in activity_rows[:10]
    ] or ["- 현재 작성자 이메일과 일치하는 커밋 근거가 없습니다."]

    lines = [
        "# M1 프로젝트 증거 기록",
        "",
        f"> 분석 실행으로 자동 갱신: {datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')}",
        "",
        "## 프로젝트 요약",
        "",
        "- 담당 직무: M1 경영기획·기업구조",
        "- 자료 기간: 2020~2024년",
        f"- 원본 CSV·표별 메타데이터가 확인된 M1 KOSIS 표: {len(source_table_ids)}개",
        f"- 생성된 정제 CSV: {len(processed_files)}개",
        "- 외부자료 비교: 미확보 상태이며 최종 경제 기여 결론에 사용하지 않음",
        "",
        "## 실제 산출물",
        "",
        f"- 보고서 작성 자료: [{REPORT_MATERIALS_PATH.name}](../../outputs/M1_structure/reports/{REPORT_MATERIALS_PATH.name})",
        f"- 기초통계: [B1_annual_overview.csv](../../outputs/M1_structure/tables/B1_annual_overview.csv)",
        f"- 질문별 결과표: [R1_question_output_map.csv](../../outputs/M1_structure/tables/R1_question_output_map.csv)",
        f"- 검증 메모: {review_count}개 항목이 추가 확인 대상으로 기록됨",
        f"- 분석 결과 CSV: {len(table_files)}개",
        f"- 분석 그림: {len(figure_files)}개",
        "",
        "## 기초 수치 확인",
        "",
        "| 연도 | 기업 수(개) | 종사자 수(명) | 매출액(십억원) |",
        "| ---: | ---: | ---: | ---: |",
        f"| {first['year']} | {first['firm_count']} | {first['worker_count']} | {first['sales_billion_krw']} |",
        f"| {last['year']} | {last['firm_count']} | {last['worker_count']} | {last['sales_billion_krw']} |",
        "",
        "이 수치는 중견기업 통계의 공표 총계이며, 전체 산업이나 국가 경제의 분모를 뜻하지 않습니다.",
        "",
        "## M1 커밋 근거",
        "",
        *commit_lines,
        "",
        "## 자동 기록 범위와 한계",
        "",
        "이 기록은 실행 결과 파일과 고정 브랜치의 로컬 Git 작성자 이메일에 맞는 커밋을 모읍니다. 커밋만으로 개인의 판단·학습·실제 작업 분담·AI 제안 검증을 단정하지 않습니다. 확인되지 않은 개인 성과는 생성하지 않습니다.",
        "",
    ]
    return "\n".join(lines)


def _update_readme():
    """README의 M1 자동 생성 구역만 최신 데이터·검증 건수로 갱신한다."""
    if not README_PATH.is_file():
        raise FileNotFoundError(f"README 파일이 없습니다: {README_PATH}")
    content = README_PATH.read_text(encoding="utf-8")
    if content.count(README_START) != 1 or content.count(README_END) != 1:
        raise ValueError(
            "README의 M1 자동 생성 시작·끝 표시가 정확히 한 쌍 있어야 합니다."
        )
    start = content.index(README_START) + len(README_START)
    end = content.index(README_END)
    if end < start:
        raise ValueError("README의 자동 생성 표시 순서가 올바르지 않습니다.")

    source_table_count = len(_read_m1_source_table_ids())
    validation_rows = _read_csv_rows(TABLE_DIR / "V_data_validation.csv")
    review_count = sum(
        row.get("status") == "review_note" for row in validation_rows
    )
    generated = "\n".join([
        "",
        "## 자동 갱신되는 M1 분석 근거",
        "",
        f"- 원본 CSV·표별 메타데이터 확인 표: {source_table_count}개, 분석 기간: 2020~2024년",
        f"- 검증표의 추가 확인 항목: {review_count}건",
        "- 결과 표·그림·기초통계는 아래 자동 생성 기록에서 확인할 수 있습니다.",
        "- [자동 생성 프로젝트 증거](./project_evidence.md)",
        "- [보고서 작성 자료](../../outputs/M1_structure/reports/analysis_report_materials.md)",
        "- [커밋 근거 로그](./activity_log.csv)",
        "",
    ])
    updated = content[:start] + generated + content[end:]
    README_PATH.write_text(updated, encoding="utf-8", newline="\n")


def update_member_portfolio():
    """활동 로그·프로젝트 증거·README 자동 생성 구역을 차례로 갱신한다."""
    update_activity_log()
    PROJECT_EVIDENCE_PATH.write_text(
        _build_project_evidence(),
        encoding="utf-8",
        newline="\n",
    )
    _update_readme()
    print(
        "분석 근거와 연결 결과를 portfolio/member_01에 자동 반영했습니다."
    )
    return PROJECT_EVIDENCE_PATH


if __name__ == "__main__":
    update_member_portfolio()
