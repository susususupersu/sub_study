"""M1 Markdown 보고서와 그림을 브라우저용 단일 HTML 파일로 내보낸다.

Python 기본 라이브러리와 같은 폴더의 m1_export_pdf.py 변환 함수를 사용한다.
외부 Python 패키지 설치는 필요하지 않다.
"""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\reporting\export\m1_export_html.py
from __future__ import annotations

# html·re·sys·pathlib는 Python 기본 라이브러리이며 PDF 변환기는 로컬 모듈이다.
import html
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# 공통 Markdown 변환기를 재사용해 HTML과 PDF의 표·그림 처리를 맞춘다.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import m1_export_pdf as pdf_mod

ROOT = Path(__file__).resolve().parents[4]
REP_DIR = ROOT / "outputs" / "M1_structure" / "reports"
MD_PATH = REP_DIR / "M1_structure_analysis_report.md"
HTML_PATH = REP_DIR / "M1_structure_analysis_report.html"

HTML_CSS = """
:root {
  --primary: #1f4e79;
  --accent: #2e75b6;
  --bg: #f4f6f9;
  --surface: #ffffff;
  --text: #1f2937;
  --muted: #4b5563;
  --border: #d1d5db;
  --tint: #f0f5fa;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  font-family: "Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
  font-size: 14.5px;
  line-height: 1.68;
  color: var(--text);
  background: var(--bg);
  margin: 0;
  padding: 24px 16px 48px;
}
.container {
  max-width: 1080px;
  margin: 0 auto;
  background: var(--surface);
  padding: 36px 44px;
  border-radius: 10px;
  box-shadow: 0 2px 16px rgba(15, 23, 42, 0.08);
}
.meta-banner {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 18px;
  font-size: 12.5px;
  color: var(--muted);
  background: var(--tint);
  border: 1px solid #d7e3ef;
  border-radius: 6px;
  padding: 10px 14px;
  margin-bottom: 18px;
}
.toc {
  background: #f8fafc;
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 12px 18px;
  margin: 14px 0 22px;
}
.toc summary {
  cursor: pointer;
  font-weight: 700;
  color: var(--primary);
  font-size: 14px;
}
.toc ul {
  margin: 8px 0 0;
  padding-left: 18px;
  columns: 2;
  column-gap: 24px;
}
.toc li {
  font-size: 13px;
  margin: 3px 0;
  break-inside: avoid;
}
.toc a { color: var(--accent); text-decoration: none; }
.toc a:hover { text-decoration: underline; }
h1.report-title {
  background: linear-gradient(135deg, #1f4e79 0%, #2e75b6 100%);
  color: #ffffff;
  font-size: 24px;
  padding: 22px 26px;
  margin: 0 0 14px;
  border-radius: 8px;
  line-height: 1.38;
}
h2 {
  font-size: 19px;
  color: var(--primary);
  border-bottom: 2px solid var(--primary);
  padding-bottom: 6px;
  margin: 28px 0 12px;
}
h3 {
  font-size: 15.5px;
  color: var(--accent);
  margin: 20px 0 8px;
}
p { margin: 6px 0 10px; }
ul, ol { margin: 6px 0 12px; padding-left: 22px; }
li { margin: 3px 0; }
hr { border: none; border-top: 1px solid var(--border); margin: 20px 0; }
blockquote {
  margin: 12px 0;
  padding: 10px 16px;
  background: var(--tint);
  border-left: 4px solid var(--primary);
  border-radius: 0 6px 6px 0;
}
code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 12.5px;
  background: #f3f4f6;
  padding: 1px 5px;
  border-radius: 4px;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.table-wrap {
  overflow-x: auto;
  margin: 10px 0 16px;
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 12.8px;
}
th {
  background: var(--primary);
  color: #ffffff;
  font-weight: 700;
  padding: 8px 8px;
  border: 1px solid #cbd5e1;
  white-space: nowrap;
}
td {
  padding: 7px 8px;
  border: 1px solid var(--border);
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #f8fafc; }
tbody tr:hover { background: #eef4fb; }
figure.fig {
  margin: 18px 0 22px;
  text-align: center;
  background: #ffffff;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px;
}
figure.fig img {
  max-width: 100%;
  height: auto;
  border-radius: 4px;
}
figcaption {
  font-size: 12.5px;
  color: var(--muted);
  margin-top: 8px;
}
figcaption .path { color: #9ca3af; font-size: 11.5px; }
footer {
  margin-top: 32px;
  padding-top: 14px;
  border-top: 1px solid var(--border);
  font-size: 12px;
  color: #6b7280;
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 8px;
}
@media (max-width: 720px) {
  .container { padding: 20px 16px; }
  .toc ul { columns: 1; }
}
@media print {
  body { background: #ffffff; padding: 0; }
  .container { box-shadow: none; padding: 0; max-width: none; }
}
"""


def add_heading_ids_and_toc(body_html: str) -> tuple[str, str]:
    """제목에 이동용 ID를 붙이고 h2 목차 HTML을 만든다."""
    toc_items: list[str] = []
    idx = 0

    def repl(match: re.Match[str]) -> str:
        """제목 번호를 매기고 h2 항목을 목차에 추가한다."""
        nonlocal idx
        idx += 1
        tag, attrs, inner = match.group(1), match.group(2), match.group(3)
        anchor = f"sec-{idx}"
        plain = re.sub(r"<[^>]+>", "", inner).strip()
        if tag == "h2":
            toc_items.append(f'<li><a href="#{anchor}">{html.escape(plain)}</a></li>')
        return f'<{tag} id="{anchor}"{attrs}>{inner}</{tag}>'

    updated = re.sub(r"<(h2)([^>]*)>(.*?)</h2\s*>", repl, body_html, flags=re.DOTALL)
    updated = re.sub(r"(<table\b[^>]*>.*?</table>)", r'<div class="table-wrap">\1</div>', updated, flags=re.DOTALL)
    if toc_items:
        toc_html = (
            '<details class="toc" open><summary>목차</summary><ul>'
            + "".join(toc_items)
            + "</ul></details>"
        )
    else:
        toc_html = ""
    return updated, toc_html


def main() -> None:
    """최종 보고서 Markdown을 읽어 그림 내장형 HTML을 생성한다."""
    if not MD_PATH.exists():
        raise FileNotFoundError(f"Source report not found: {MD_PATH}")
    md_text = MD_PATH.read_text(encoding="utf-8")
    body_html, img_count = pdf_mod.md_to_html_body(md_text)
    body_html, toc_html = add_heading_ids_and_toc(body_html)

    # 목차가 있으면 첫 번째 보고서 제목 바로 뒤에 배치한다.
    if toc_html:
        body_html = re.sub(r"(</h1>)", r"\1\n" + toc_html, body_html, count=1)

    full_html = (
        '<!DOCTYPE html>\n'
        '<html lang="ko">\n'
        '<head>\n'
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '  <title>M1 기업구조 분석 보고서 (2020~2024)</title>\n'
        f'  <style>{HTML_CSS}</style>\n'
        '</head>\n'
        '<body>\n'
        '  <main class="container">\n'
        '    <div class="meta-banner">\n'
        '      <span><strong>모듈:</strong> M1_structure</span>\n'
        '      <span><strong>원본:</strong> outputs/M1_structure/reports/M1_structure_analysis_report.md</span>\n'
        f'      <span><strong>포함 그래프:</strong> {img_count}개 (Base64 내장, 단독 실행 가능)</span>\n'
        '    </div>\n'
        f'    {body_html}\n'
        '    <footer>\n'
        '      <span>M1 경영기획 · 기업구조 분석 보고서 (2020~2024)</span>\n'
        '      <span>VS Code Live Preview / 웹 브라우저 단독 열람용 HTML</span>\n'
        '    </footer>\n'
        '  </main>\n'
        '</body>\n'
        '</html>\n'
    )

    HTML_PATH.write_text(full_html, encoding="utf-8")
    size = HTML_PATH.stat().st_size
    print(f"HTML_OK path={HTML_PATH} size={size} embedded_images={img_count}")


if __name__ == "__main__":
    main()
