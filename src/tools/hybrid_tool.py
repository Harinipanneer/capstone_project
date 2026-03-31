from langchain.tools import tool
from src.api.v1.services.query_service import _hybrid_search

@tool
def hybrid_tool(query: str) -> str:
    """
    Hybrid search tool that combines vector search and full text search.
    
    Args:
        query (str): The user's query to search for in documents.
    
    Returns:
        str: Combined search results including document content, source, and page.
    """
    docs = _hybrid_search(query, k=3)
    
    results = []
    for i, doc in enumerate(docs):
        results.append(
            f"Document {i+1} - Page {doc.get('metadata', {}).get('page', 'N/A')}:\n"
            f"Content: {doc['content']}\n"
            f"Source: {doc['metadata'].get('source', 'unknown')}\n"
            f"Confidence Score: {doc['metadata'].get('confidence', 'N/A')}\n"
        )
    
    return "\n".join(results)