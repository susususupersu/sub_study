# M1 보고서 보조 도구

핵심 분석이 [`report_materials.py`](./report_materials.py)를 호출해 Markdown 보고서를 만듭니다. 추가 표·그림은 `supplementary/`, Markdown을 HTML·PDF로 변환하는 도구는 `export/`에 있습니다. 명령은 저장소 루트에서 실행하고 결과는 `outputs/M1_structure/`에 저장합니다.

## 각 파일이 하는 일

| 파일 | 쉬운 설명 |
| --- | --- |
| [`supplementary/m1_verify_and_summarize.py`](./supplementary/m1_verify_and_summarize.py) | 11개 원본 표의 형태·합계·결측 기호를 확인하고 보조 표·그림을 만듭니다. |
| [`supplementary/m1_generate_remaining_outputs.py`](./supplementary/m1_generate_remaining_outputs.py) | 규모·업력·판정기준·제조업 추가 표·그림을 만듭니다. |
| [`supplementary/m1_descriptive_stats.py`](./supplementary/m1_descriptive_stats.py) | 평균·중앙값·범위, 연간 변화, 집중도(CR2·CR5·HHI) 보조 통계표를 만듭니다. |
| [`supplementary/m1_descriptive_charts.py`](./supplementary/m1_descriptive_charts.py) | 기술통계표에서 F8~F10 그림을 만듭니다. 먼저 통계표를 생성합니다. |
| [`export/m1_export_html.py`](./export/m1_export_html.py) | 최종 Markdown 보고서와 그림을 단일 HTML로 만듭니다. |
| [`export/m1_export_pdf.py`](./export/m1_export_pdf.py) | 같은 Markdown 보고서를 PDF로 저장합니다. Windows에 Chrome 또는 Edge가 필요합니다. |
| `report_materials.py` | `analysis.py`가 부르는 내부 모듈입니다. 질문별 표·그림 연결과 보고서 작성 자료를 생성하며 직접 실행하지 않습니다. |

## 언제 실행하나요?

평소에는 [상위 안내](../README.md)의 전처리와 핵심 분석만 실행하면 됩니다. 추가 보고서 자료가 필요할 때 아래 순서로 실행합니다.

```powershell
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_verify_and_summarize.py
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_generate_remaining_outputs.py
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_stats.py
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_charts.py
uv run --no-sync python analysis\M1_structure\reporting\export\m1_export_html.py
uv run --no-sync python analysis\M1_structure\reporting\export\m1_export_pdf.py
```

`m1_descriptive_charts.py`는 바로 앞 단계에서 만든 D 표를 사용합니다. HTML·PDF는 보고서 Markdown을 읽어 새로 저장하므로, 실행 전에 보고서 내용을 검토하세요. 파일별 입력·출력은 [결과표](../../../outputs/M1_structure/tables/README.md), [그림](../../../outputs/M1_structure/figures/README.md), [보고서](../../../outputs/M1_structure/reports/README.md) 안내를 참고합니다.
