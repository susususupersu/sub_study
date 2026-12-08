"""Inventory the verified KOSIS subtree. No credentials or real data in test fixtures."""
from urllib.parse import urlencode
from src.collection.kosis import fetch_json

LIST_URL = "https://kosis.kr/openapi/statisticsList.do"

def list_children(parent_id):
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
    if not root_id or not root_id.strip():
        raise ValueError("Verified subtree ID required")
    seen, tables = set(), {}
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
