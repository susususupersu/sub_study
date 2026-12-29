# ============================================================
# Q4. 신규 채용 이유와 채용 애로사항은 무엇인가?
# 자료: KOSIS 2024년 중견기업 기본통계 (세부업종 12개)
# 실행: 이 파일을 그대로 실행 (같은 폴더의 common.py 필요)
#       그래프 창을 닫아야 다음 단계로 넘어감
# ============================================================
import pandas as pd                    # 표(엑셀)를 다루는 도구
import matplotlib.pyplot as plt        # 그래프를 그리는 도구

from common import (
    M3_hiring_reasons,
    M3_hiring_difficulties,
)

# %% 데이터 읽기
reason = M3_hiring_reasons()              # 신규채용 사유(%)
difficulty = M3_hiring_difficulties()     # 채용 애로사항(%)


# %% 4. 신규 채용 이유와 애로사항
def clean(table):
    """'사례수' 열을 빼고 비율(%) 열만 남긴다"""
    result = table.drop(columns=[c for c in table.columns if "사례수" in c])
    result.columns = [c.replace(" (%)", "") for c in result.columns]
    return result


reason_pct = clean(reason)
difficulty_pct = clean(difficulty)
print("\n[4] 신규채용 이유(%)\n", reason_pct)
print("\n[4] 채용 애로사항(%)\n", difficulty_pct)

# '이직자 발생'이 너무 커서, 그다음 이유도 따로 확인
others = reason_pct.drop(columns="이직자 발생")
print("\n[4] 이직자 발생을 뺀 1위 채용 이유\n",
      pd.DataFrame({"이유": others.idxmax(axis=1), "비율(%)": others.max(axis=1)}))
print("\n[4] 업종별 1위 애로사항\n",
      pd.DataFrame({"애로사항": difficulty_pct.idxmax(axis=1),
                    "비율(%)": difficulty_pct.max(axis=1)}))

difficulty_pct.plot(kind="barh", stacked=True, figsize=(11, 6))
plt.title("업종별 채용 애로사항(%)")
plt.ylabel("")
plt.gca().invert_yaxis()
plt.legend(bbox_to_anchor=(1, 1))
plt.tight_layout()
plt.show()
