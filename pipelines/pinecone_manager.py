import json
from pathlib import Path
import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = os.getenv("PINECONE_INDEX")
PINECONE_REGION = os.getenv("PINECONE_REGION")
PINECONE_CLOUD = os.getenv("PINECONE_CLOUD")

EMBED_PATH = Path("data/embeddings")

EMBEDDING_DIM = 512   # 1SOURCE OF TRUTH


def init_pinecone():
    pc = Pinecone(api_key=PINECONE_API_KEY)

    if INDEX_NAME not in pc.list_indexes().names():
        pc.create_index(
            name=INDEX_NAME,
            dimension=EMBEDDING_DIM,
            metric="cosine",
            spec=ServerlessSpec(
                cloud=PINECONE_CLOUD,
                region=PINECONE_REGION
            )
        )
        print(f"Created Pinecone index: {INDEX_NAME}")

    return pc.Index(INDEX_NAME)


def upload_embeddings():
    index = init_pinecone()

    for file in EMBED_PATH.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            doc = json.load(f)

        vectors = []

        for i, vector in enumerate(doc["embeddings"]):
            if len(vector) != EMBEDDING_DIM:
                raise ValueError(f"Embedding dimension mismatch in {file.name}")

            vectors.append((
                f"{doc['document_id']}_{i}",
                vector,
                {
                    "document_id": doc["document_id"],
                    "source_weight": doc["source_weight"],
                    **doc.get("metadata", {})
                }
            ))

        index.upsert(vectors)
        print(f"Uploaded: {file.name}")
