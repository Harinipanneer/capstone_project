# Handles DB connection + embeddings

import os
from dotenv import load_dotenv
from langchain_postgres import PGVector
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

PG_CONNECTION = os.getenv("PG_CONNECTION_STRING")
print(PG_CONNECTION)

def get_embeddings():
    # Converts text → vectors
    return GoogleGenerativeAIEmbeddings(
        model=os.getenv("GOOGLE_EMBEDDINGS_MODEL"),
        api_key=os.getenv("GOOGLE_API_KEY"),
        output_dimensionality= 1536
    )

def get_vector_store(collection_name="hr_support_desk"):
    # Connects to PGVector
    return PGVector(
        collection_name=collection_name,
        connection=PG_CONNECTION,
        embeddings=get_embeddings(),
        use_jsonb=True
    )