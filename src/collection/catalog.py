"""Inventory the verified KOSIS subtree. No credentials or real data in test fixtures."""
from urllib.parse import urlencode
from src.collection.kosis import fetch_json

LIST_URL = "https://kosis.kr/openapi/statisticsList.do"

def list_children(parent_id):
    """지정한 KOSIS 분류 ID의 하위 목록을 조회합니다.

    Args: parent_id — KOSIS에서 확인한 분류 목록 ID.
    Returns: 분류/통계표 행의 딕셔너리 목록.
    Raises: 응답 형식이 예상과 다르거나 API 오류가 있으면 ValueError.
    """
    rows = fetch_json(LIST_URL, {
        "method": "getList", "vwCd": "MT_ZTITLE",
        "parentListId": parent_id, "jsonVD": "Y",
    })
    if not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows):
        raise ValueError("Unexpected KOSIS list response")
    if any("err" in r or "errMsg" in r for r in rows):
        raise ValueError("KOSIS list error")
    return rows

def inventory(root_id, fetch=list_children, max_nodes=500):
    """분류 트리를 순회해 통계표 ID를 중복 없이 목록화합니다.

    max_nodes는 잘못된 분류 경로의 무한 순회를 막는 안전 상한입니다.
    결과 상태는 '목록만 확인'이므로 메타데이터 승인과는 별개입니다.
    """
    if not root_id or not root_id.strip():
        raise ValueError("Verified subtree ID required")
    # seen은 이미 방문한 분류, tables는 (기관 ID, 표 ID)별 중복 제거 사전입니다.
    seen, tables = set(), {}
    # 너비 우선 탐색: 확인할 분류 ID를 대기열에 넣고 하나씩 방문합니다.
    queue = [root_id]
    while queue:
        node = queue.pop(0)
        if node in seen:
            continue
        if len(seen) >= max_nodes:
            raise RuntimeError("Traversal limit reached; inventory incomplete")
        seen.add(node)
        for row in fetch(node):
            org, tbl = row.get("ORG_ID"), row.get("TBL_ID")
            child = row.get("LIST_ID")
            if org and tbl:
                key = (str(org), str(tbl))
                name = row.get("TBL_NM")
                if not name:
                    raise ValueError("Missing table name")
                if key in tables and tables[key]["table_name"] != name:
                    raise ValueError("Conflicting names for table ID")
                # 표 ID가 확인되면 공식 URL과 '메타데이터 미검수' 상태로만 기록합니다.
                tables[key] = {
                    "dataset_id": f"{key[0]}:{key[1]}",
                    "org_id": key[0], "table_id": key[1], "table_name": name,
                    "source_url": "https://kosis.kr/statHtml/statHtml.do?" +
                        urlencode({"orgId": key[0], "tblId": key[1]}),
                    "status": "listed_metadata_pending",
                }
            elif child and child != node:
                queue.append(str(child))
            else:
                raise ValueError("Unknown listing row; review API response")
    if not tables:
        raise ValueError("No tables found; verify subtree and access")
    return [tables[k] for k in sorted(tables)]

# Official KOSIS topic tree root per API guide (not a guessed subtree ID).
TARGET_PATH = ("기업경영", "중견기업 기본통계", "중견기업", "2015년 이후")

def _normalized(name):
    return "".join(str(name).split())

def discover_scope(fetch=list_children, root="A", path=TARGET_PATH):
    """승인된 분류 경로를 정확히 따라가 최종 하위 목록 ID를 찾습니다.

    같은 이름의 후보가 0개 또는 2개 이상이면 임의 선택하지 않고 중단합니다.
    """
    """Follow the exact approved topic path, never select ambiguous matches."""
    node = root
    evidence = []
    for segment in path:
        matches = [r for r in fetch(node)
                   if r.get("LIST_ID") and not r.get("TBL_ID")
                   and _normalized(r.get("LIST_NM", "")) == _normalized(segment)]
        if len(matches) != 1:
            raise ValueError(f"Expected one exact category: {segment}; found {len(matches)}")
        row = matches[0]
        node = str(row["LIST_ID"])
        evidence.append({"name": str(row["LIST_NM"]), "list_id": node})
    return node, evidence
