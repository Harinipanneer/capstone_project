import re
from src.core.db import get_vector_store
import os
from dotenv import load_dotenv
import psycopg
from psycopg.rows import dict_row

load_dotenv()


_raw_conn = os.getenv("PG_CONNECTION_STRING", "").replace(
    "postgresql+psycopg", "postgresql"
)

_KEYWORD_PATTERNS = [
    r"[A-Z]{2,}-\d{4}-\w+",
    r"\b[A-Z]{2,5}\b",
    r"\d{6,}",
]

_KEYWORD_RE = re.compile("|".join(_KEYWORD_PATTERNS))


def _detect_mode(query: str) -> str:
    stripped = query.strip()

    if _KEYWORD_RE.search(stripped):
        return "keyword"

    if len(stripped.split()) <= 3:
        return "hybrid"

    return "vector"


def query_documents(query: str, k: int = 5) -> list[dict]:
    mode = _detect_mode(query)
    print("embedd model:",mode)

    if mode == "keyword":
        return fts_search(query, k)

    if mode == "hybrid":
        return _hybrid_search(query, k)

    vector_store = get_vector_store()
    docs = vector_store.similarity_search(query, k=k)

    return [{"content": d.page_content, "metadata": d.metadata} for d in docs]


def fts_search(query: str, k: int = 5, collection_name="hr_support_desk"):
    sql = """
        SELECT
            e.document AS content,
            e.cmetadata AS metadata,
            ts_rank(
                to_tsvector('english', e.document),
                plainto_tsquery('english', %(query)s)
            ) AS fts_rank
        FROM langchain_pg_embedding e
        JOIN langchain_pg_collection c ON c.uuid = e.collection_id
        WHERE c.name = %(collection)s
          AND to_tsvector('english', e.document)
              @@ plainto_tsquery('english', %(query)s)
        ORDER BY fts_rank DESC
        LIMIT %(k)s;
    """

    with psycopg.connect(_raw_conn, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, {
                "query": query,
                "collection": collection_name,
                "k": k
            })
            rows = cur.fetchall()

    return [
        {
            "content": r["content"],
            "metadata": r["metadata"]
        }
        for r in rows
    ]


def _hybrid_search(query: str, k: int = 5):
    vector_store = get_vector_store()

    vector_docs = vector_store.similarity_search(query, k=k)
    fts_docs = fts_search(query, k=k)

    scores = {}
    data = {}

    for rank, doc in enumerate(vector_docs):
        key = hash(doc.page_content)
        scores[key] = scores.get(key, 0) + 1 / (60 + rank + 1)
        data[key] = {"content": doc.page_content, "metadata": doc.metadata}

    for rank, doc in enumerate(fts_docs):
        key = hash(doc["content"])
        scores[key] = scores.get(key, 0) + 1 / (60 + rank + 1)
        data[key] = doc

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return [data[k] for k, _ in ranked[:k]]


