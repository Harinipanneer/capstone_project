from langchain.tools import tool
from src.core.db import get_vector_store
from src.api.v1.services.query_service import query_documents


@tool
def search_docs(query: str) -> str:
    """Search relevant information from uploaded documents."""
    docs = query_documents(query, k=3)

    results = []

    for i, doc in enumerate(docs):
        content = doc.get("content", "")
        metadata = doc.get("metadata", {})

        source = metadata.get("source", "unknown")
        page = metadata.get("page", "N/A")

        results.append(
            f"""
[Document {i+1}]
Content: {content}
Source: {source}
Page: {page}
"""
        )

    return "\n\n".join(results)


