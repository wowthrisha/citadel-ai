import os
import json
from dotenv import load_dotenv
from pathlib import Path
from pinecone import Pinecone
import tensorflow_hub as hub
import numpy as np

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = os.getenv("PINECONE_INDEX")

# Load embedding model (same as ingestion)
EMBED_MODEL = hub.load("https://tfhub.dev/google/universal-sentence-encoder/4")

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)


def embed_query(text: str):
    vector = EMBED_MODEL([text]).numpy()[0]
    return vector.tolist()

def retrieve_evidence(query: str, top_k: int = 8):
    query_vec = embed_query(query)

    result = index.query(
        vector=query_vec,
        top_k=top_k,
        include_metadata=True
    )

    evidences = []
    for match in result["matches"]:
        evidences.append({
            "id": match["id"],
            "score": match["score"],
            "text": match["metadata"].get("text", ""),
            "source_weight": match["metadata"].get("source_weight", 0),
            "metadata": match["metadata"]
        })

    return evidences


def enforce_citation_policy(evidences):
    strong_sources = [e for e in evidences if e["source_weight"] >= 0.5]

    if not strong_sources:
        return {
            "status": "REFUSE",
            "message": "Insufficient high-credibility evidence to provide a reliable answer."
        }

    allow_citation = any(e["source_weight"] >= 0.5 for e in strong_sources)

    if allow_citation:
        return {
            "status": "ALLOW",
            "evidences": strong_sources
        }
    else:
        return {
            "status": "LOW_CONFIDENCE",
            "message": " This response is based on low-confidence sources and should be treated as indicative, not authoritative.",
            "evidences": evidences
        }
if __name__ == "__main__":
    q = "What are the current fintech investment trends in India?"
    ev = retrieve_evidence(q)
    decision = enforce_citation_policy(ev)
    print(json.dumps(decision, indent=2))
