"""대시보드와 보고서에 쓰는 기초통계와 탐색적 연관성을 계산한다."""

import pandas as pd


def describe_metrics(frame, labels):
    """분류 관측의 기초통계를 지표별로 계산하고 유효·결측 건수를 표시한다."""
    rows = []
    for field, label in labels.items():
        values = pd.to_numeric(frame[field], errors="coerce")
        rows.append({
            "지표": label,
            "유효": values.count(),
            "결측": values.isna().sum(),
            "평균": values.mean(),
            "표준편차": values.std(ddof=1),
            "최솟값": values.min(),
            "하위 25%": values.quantile(.25),
            "중앙값": values.median(),
            "상위 25%": values.quantile(.75),
            "최댓값": values.max(),
        })
    return pd.DataFrame(rows).round(2)


def growth_associations(frame, firm, outcomes):
    """같은 기간의 산업별 변화율을 쌍별로 대조해 기술적 Pearson·Spearman을 반환한다."""
    rows = []
    for outcome, label in outcomes.items():
        pairs = frame[[firm, outcome]].dropna()
        pearson = spearman = None
        note = "탐색적 기술통계"
        # 한 축이 상수거나 유효 산업이 셋보다 적으면 계수를 해석하지 않는다.
        if len(pairs) < 3 or pairs.nunique().min() < 2:
            note = "유효 산업 3개 미만 또는 한 지표에 변동 없음"
        else:
            pearson = pairs[firm].corr(pairs[outcome])
            # 순위의 Pearson 상관을 써서 별도 의존성 없이 동률 평균 순위를 처리한다.
            ranks = pairs.rank(method="average")
            spearman = ranks[firm].corr(ranks[outcome])
        rows.append({
            "비교": f"기업 수 변화율 ↔ {label} 변화율",
            "유효 산업 수": len(pairs),
            "제외 산업 수": len(frame) - len(pairs),
            "Pearson": pearson,
            "Spearman": spearman,
            "비고": note,
        })
    return pd.DataFrame(rows).round(3)
