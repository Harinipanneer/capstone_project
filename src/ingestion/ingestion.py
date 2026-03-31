from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.core.db import get_vector_store


def load_document(file_path):
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
        docs = loader.load()
    else:
        try:
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()
        except:
            loader = TextLoader(file_path, encoding="latin-1")
            docs = loader.load()

    # add metadata
    for doc in docs:
        doc.metadata["source"] = file_path

    return docs


def ingest_file(file_path):
    docs = load_document(file_path)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    vector_store = get_vector_store()
    vector_store.add_documents(chunks)