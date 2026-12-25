"""M1 Markdown 보고서를 HTML로 변환해 PDF로 내보낸다.

Python 기본 라이브러리만 사용한다. PDF 출력에는 Windows에 설치된 Chrome 또는
Edge가 필요하며, 별도 Python 패키지를 설치하지 않는다.
"""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\reporting\export\m1_export_pdf.py
from __future__ import annotations

# base64·html·re·subprocess·tempfile·pathlib·sys는 모두 Python 기본 라이브러리다.
import base64
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[4]
REP_DIR = ROOT / "outputs" / "M1_structure" / "reports"
MD_PATH = REP_DIR / "M1_structure_analysis_report.md"
PDF_PATH = REP_DIR / "M1_structure_analysis_report.pdf"

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]


def inline_md(text: str) -> str:
    """간단한 Markdown 인라인 문법을 안전한 HTML 문자열로 바꾼다."""
    s = html.escape(text)
    # 인라인 코드 표기를 HTML 코드 태그로 바꾼다.
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    # Markdown 링크 표기를 HTML 링크 태그로 바꾼다.
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    # 굵게·기울임 표기를 HTML 태그로 바꾼다.
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def img_to_data_uri(img_path: Path) -> str:
    """PNG 그림을 HTML 안에 삽입할 수 있는 Base64 URI로 변환한다."""
    data = img_path.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"


def md_to_html_body(md_text: str) -> tuple[str, int]:
    """Markdown의 제목·목록·표·그림을 HTML 본문으로 바꾸고 그림 수를 반환한다."""
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    img_count = 0
    in_ul = False
    in_ol = False

    def close_lists():
        """열려 있는 목록 태그를 닫아 다음 Markdown 블록과 분리한다."""
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            close_lists()
            i += 1
            continue

        # 구분선, 그림, 제목, 인용, 표, 목록 순서로 블록을 변환한다.
        if re.match(r"^-{3,}$", ln.strip()):
            close_lists()
            out.append("<hr/>")
            i += 1
            continue

        # 그림 경로는 보고서 폴더를 기준으로 찾고 HTML에 직접 포함한다.
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", ln.strip())
        if m_img:
            close_lists()
            alt, rel = m_img.group(1), m_img.group(2)
            target = (MD_PATH.parent / rel).resolve()
            if target.exists():
                uri = img_to_data_uri(target)
                out.append(
                    f'<figure class="fig"><img src="{uri}" alt="{html.escape(alt)}" />'
                    f'<figcaption>{html.escape(alt)} <span class="path">({html.escape(rel)})</span></figcaption></figure>'
                )
                img_count += 1
            else:
                out.append(f'<p class="missing">[이미지 누락: {html.escape(rel)}]</p>')
            i += 1
            continue

        # 제목 단계와 본문 구조를 HTML 제목 태그로 보존한다.
        m_h = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if m_h:
            close_lists()
            lvl = len(m_h.group(1))
            cls = ' class="report-title"' if lvl == 1 else ""
            out.append(f"<h{lvl}{cls}>{inline_md(m_h.group(2))}</h{lvl}>")
            i += 1
            continue

        # 인용문은 별도 블록으로 표시한다.
        if ln.lstrip().startswith(">"):
            close_lists()
            qtext = ln.lstrip()[1:].strip()
            out.append(f"<blockquote>{inline_md(qtext)}</blockquote>")
            i += 1
            continue

        # Markdown 표의 헤더·행을 HTML 표로 변환한다.
        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:\-\|]+\|\s*$", lines[i + 1]):
            close_lists()
            headers = [c.strip() for c in ln.strip().strip("|").split("|")]
            align_cells = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            aligns = []
            for a in align_cells:
                if a.startswith(":") and a.endswith(":"):
                    aligns.append("center")
                elif a.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("left")
            out.append("<table><thead><tr>")
            for j, h in enumerate(headers):
                al = aligns[j] if j < len(aligns) else "left"
                out.append(f'<th style="text-align:{al}">{inline_md(h)}</th>')
            out.append("</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                out.append("<tr>")
                for j, c in enumerate(cells):
                    al = aligns[j] if j < len(aligns) else "left"
                    out.append(f'<td style="text-align:{al}">{inline_md(c)}</td>')
                out.append("</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        # 순서 없는 목록 항목을 HTML 목록으로 변환한다.
        m_ul = re.match(r"^(\s*)-\s+(.*)$", ln)
        if m_ul:
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_md(m_ul.group(2))}</li>")
            i += 1
            continue

        # 순서 있는 목록 항목을 HTML 목록으로 변환한다.
        m_ol = re.match(r"^(\s*)\d+\.\s+(.*)$", ln)
        if m_ol:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{inline_md(m_ol.group(2))}</li>")
            i += 1
            continue

        close_lists()
        out.append(f"<p>{inline_md(ln)}</p>")
        i += 1

    close_lists()
    return "\n".join(out), img_count


CSS = """
@page {
  size: A4;
  margin: 16mm 14mm 18mm 14mm;
  @bottom-left {
    content: "M1 경영기획 · 기업구조 분석 보고서 (2020~2024)";
    font-family: "Malgun Gothic", sans-serif;
    font-size: 7.5pt;
    color: #666666;
  }
  @bottom-right {
    content: counter(page) " / " counter(pages);
    font-family: "Malgun Gothic", sans-serif;
    font-size: 7.5pt;
    color: #666666;
  }
}
* { box-sizing: border-box; }
body {
  font-family: "Malgun Gothic", "Apple SD Gothic Neo", sans-serif;
  font-size: 9.2pt;
  line-height: 1.49;
  color: #1f2937;
  margin: 0;
  padding: 0;
}
h1.report-title {
  background: #1f4e79;
  color: #ffffff;
  font-size: 16pt;
  padding: 18px 20px;
  margin: 0 0 12px 0;
  border-radius: 4px;
  line-height: 1.35;
}
h2 {
  font-size: 12.5pt;
  color: #1f4e79;
  border-bottom: 2px solid #1f4e79;
  padding-bottom: 4px;
  margin: 18px 0 8px 0;
  page-break-after: avoid;
}
h3 {
  font-size: 10.5pt;
  color: #2e75b6;
  margin: 14px 0 6px 0;
  page-break-after: avoid;
}
p { margin: 3px 0 5px 0; }
ul, ol { margin: 4px 0 8px 0; padding-left: 20px; }
li { margin: 2px 0; }
hr { border: none; border-top: 1px solid #d1d5db; margin: 12px 0; }
blockquote {
  margin: 8px 0;
  padding: 8px 12px;
  background: #f0f5fa;
  border-left: 4px solid #1f4e79;
  color: #1f2937;
}
code {
  font-family: Consolas, "Malgun Gothic", monospace;
  font-size: 8.2pt;
  background: #f3f4f6;
  padding: 1px 4px;
  border-radius: 3px;
}
a { color: #2e75b6; text-decoration: none; }
table {
  width: 100%;
  border-collapse: collapse;
  margin: 7px 0 11px 0;
  font-size: 7.7pt;
  page-break-inside: auto;
}
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
th {
  background: #1f4e79;
  color: #ffffff;
  font-weight: 700;
  padding: 5px 5px;
  border: 1px solid #cbd5e1;
}
td {
  padding: 4px 5px;
  border: 1px solid #d1d5db;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #f8fafc; }
figure.fig {
  margin: 10px 0 12px 0;
  text-align: center;
  page-break-inside: avoid;
}
figure.fig img {
  max-width: 96%;
  height: auto;
  border: 1px solid #d1d5db;
  border-radius: 3px;
  padding: 3px;
  background: #ffffff;
}
figcaption {
  font-size: 7.8pt;
  color: #4b5563;
  margin-top: 3px;
}
figcaption .path { color: #9ca3af; font-size: 7pt; }
"""


def main() -> None:
    """보고서를 임시 HTML로 렌더링해 PDF를 생성하고 결과 형식을 확인한다."""
    browser = next((b for b in CHROME_CANDIDATES if b.exists()), None)
    if not browser:
        raise RuntimeError("Chrome or Edge not found.")
    md_text = MD_PATH.read_text(encoding="utf-8")
    body, img_count = md_to_html_body(md_text)
    full_html = (
        f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">'
        f'<title>M1 기업구조 분석 보고서</title><style>{CSS}</style></head>'
        f'<body>{body}</body></html>'
    )
    with tempfile.NamedTemporaryFile(
        suffix=".html",
        delete=False,
        mode="w",
        encoding="utf-8",
        dir=REP_DIR,
    ) as tf:
        tf.write(full_html)
        tmp_html = Path(tf.name)
    try:
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={PDF_PATH}",
            "--no-pdf-header-footer",
            tmp_html.as_uri(),
        ]
        res = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        if res.returncode != 0 or not PDF_PATH.exists():
            raise RuntimeError(f"PDF export failed: rc={res.returncode} stderr={res.stderr[:400]}")
    finally:
        tmp_html.unlink(missing_ok=True)

    pdf_bytes = PDF_PATH.read_bytes()
    header = pdf_bytes[:8].decode("ascii", errors="ignore")
    pages = len(re.findall(rb"/Type\s*/Page\b", pdf_bytes))
    print(f"PDF_OK path={PDF_PATH} size={len(pdf_bytes)} header={header!r} pages={pages} embedded_images={img_count}")


if __name__ == "__main__":
    main()
