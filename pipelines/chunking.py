from pathlib import Path
import json

CLEAN_PATH = Path("data/cleaned")
CHUNK_PATH = Path("data/chunks")
CHUNK_PATH.mkdir(parents=True, exist_ok=True)

CHUNK_SIZE = 180
CHUNK_OVERLAP = 40

def split_text(words):
    start = 0
    while start < len(words):
        end = start + CHUNK_SIZE
        yield words[start:end]
        start += CHUNK_SIZE - CHUNK_OVERLAP

def chunk_documents():
    files = list(CLEAN_PATH.glob("*.json"))  # 🔐 freeze file list

    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            doc = json.load(f)

        chunks = []
        for section in doc.get("sections", []):
            words = section.split()
            for part in split_text(words):
                chunk = " ".join(part)
                if len(chunk) > 80:
                    chunks.append(chunk)

        output = {
            "document_id": doc["document_id"],
            "chunks": chunks,
            "metadata": doc["metadata"],
            "source_weight": doc["source_weight"]
        }

        with open(CHUNK_PATH / file.name, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2)

        print(f" Chunked: {file.name}")
