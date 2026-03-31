from langchain.tools import tool
from src.core.db import get_vector_store

@tool
def vector_tool(query: str) -> str:
    """
    Vector search tool for querying documents using vector embeddings.
    
    Args:
        query (str): The user's query to search for in documents.
    
    Returns:
        str: Results of the vector search including document content, source, and page.
    """
    vector_store = get_vector_store()
    docs = vector_store.similarity_search(query, k=3)
    
    results = []
    for i, doc in enumerate(docs):
        results.append(
            f"Document {i+1} - Page {doc.metadata.get('page', 'N/A')}:\n"
            f"Content: {doc.page_content}\n"
            f"Source: {doc.metadata.get('source', 'unknown')}\n"
            f"Confidence Score: {doc.metadata.get('confidence', 'N/A')}\n"
        )
    
    return "\n".join(results)