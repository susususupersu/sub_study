"""대시보드와 보고서가 공통으로 사용하는 EDA 질문 원문을 읽는다."""

from pathlib import Path
import re

PLAN_PATH = Path(__file__).resolve().parents[1] / "eda_plan.md"


def read_question_plan():
    """통합 질문 문자열과 Q1~Q8의 질문 원문을 번호 순서로 반환한다."""
    plan = PLAN_PATH.read_text(encoding="utf-8")
    # 승인된 Markdown 구역만 읽어 예시나 다른 번호 목록을 제외한다.
    integrated = re.search(r"\*\*통합 분석 질문\*\*\s+> (.+)", plan)
    section = re.search(r"^### 핵심 분석 질문\s*\n(.*?)(?=^### )", plan, re.M | re.S)
    if integrated is None or section is None:
        raise ValueError("EDA 계획의 통합 질문 또는 핵심 분석 질문을 찾을 수 없습니다.")
    questions = re.findall(r"^(\d+)\. (.+)$", section[1], re.M)
    # 계획이 바뀌어 번호가 빠지거나 중복되면 화면과 보고서 생성을 중단한다.
    if [number for number, _ in questions] != list("12345678"):
        raise ValueError("EDA 계획의 핵심 분석 질문은 1~8번 순서여야 합니다.")
    return integrated[1], {f"Q{number}": question for number, question in questions}
