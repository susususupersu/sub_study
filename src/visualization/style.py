import matplotlib as mpl
from matplotlib import font_manager

def configure():
    """설치된 한글 글꼴 후보를 찾아 Matplotlib 기본 글꼴로 설정합니다.

    Returns: 선택한 글꼴 이름. 후보가 없으면 None을 반환합니다.
    """
    # PC마다 설치된 글꼴이 다르므로 존재 여부를 확인한 뒤 선택합니다.
    available = {f.name for f in font_manager.fontManager.ttflist}
    for name in ("Malgun Gothic", "AppleGothic", "NanumGothic", "Noto Sans CJK KR"):
        if name in available:
            mpl.rcParams["font.family"] = name
            mpl.rcParams["axes.unicode_minus"] = False
            return name
    return None

