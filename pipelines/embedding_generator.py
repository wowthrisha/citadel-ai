import json
from pathlib import Path
import tensorflow as tf
import tensorflow_hub as hub
import numpy as np

CHUNK_PATH = Path("data/chunks")
EMBED_PATH = Path("data/embeddings")
EMBED_PATH.mkdir(parents=True, exist_ok=True)

# Universal Sentence Encoder (stable & production-safe)
MODEL_URL = "https://tfhub.dev/google/universal-sentence-encoder/4"
model = hub.load(MODEL_URL)

def generate_embeddings():
    for file in CHUNK_PATH.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            doc = json.load(f)

        chunks = doc["chunks"]
        if not chunks:
            continue

        embeddings = model(chunks).numpy()

        output = {
            "document_id": doc["document_id"],
            "embeddings": embeddings.tolist(),
            "metadata": doc["metadata"],
            "source_weight": doc["source_weight"]
        }

        with open(EMBED_PATH / file.name, "w", encoding="utf-8") as f:
            json.dump(output, f)

        print(f" Embedded: {file.name}")
