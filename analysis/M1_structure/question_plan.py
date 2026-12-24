"""Read the approved M1 question wording from the EDA plan."""

from pathlib import Path
import re

PLAN_PATH = Path(__file__).with_name("eda_plan.md")


def read_question_plan():
    """Return the integrated question and the eight numbered core questions."""
    plan = PLAN_PATH.read_text(encoding="utf-8")
    integrated = re.search(r"\*\*통합 분석 질문\*\*\s+> (.+)", plan)
    section = re.search(r"^### 핵심 분석 질문\s*\n(.*?)(?=^### )", plan, re.M | re.S)
    if integrated is None or section is None:
        raise ValueError("EDA 계획의 통합 질문 또는 핵심 분석 질문을 찾을 수 없습니다.")
    questions = re.findall(r"^(\d+)\. (.+)$", section[1], re.M)
    if [number for number, _ in questions] != list("12345678"):
        raise ValueError("EDA 계획의 핵심 분석 질문은 1~8번 순서여야 합니다.")
    return integrated[1], {f"Q{number}": question for number, question in questions}
