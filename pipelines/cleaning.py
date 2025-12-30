from pathlib import Path
import json
import re
from copy import deepcopy

PROCESSED_PATH = Path("data/processed")
CLEAN_PATH = Path("data/cleaned")
CLEAN_PATH.mkdir(parents=True, exist_ok=True)

MIN_SECTION_CHARS = 120

def normalize(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def extract_docling_sections(doc: dict) -> list[str]:
    sections = []
    
    text_map = {i: t.get("text", "") for i, t in enumerate(doc.get("texts", []))}

    for node in doc.get("body", {}).get("children", []):
        ref = node.get("$ref", "")
        if ref.startswith("#/texts/"):
            idx = int(ref.split("/")[-1])
            raw = text_map.get(idx, "")
            clean = normalize(raw)
            if len(clean) >= MIN_SECTION_CHARS:
                sections.append(clean)

    return sections

def clean_documents():
    for file in PROCESSED_PATH.iterdir():
        with open(file, "r", encoding="utf-8") as f:
            original = json.load(f)

        cleaned = {
            "document_id": file.stem,
            "sections": extract_docling_sections(original),
            "metadata": deepcopy(original.get("metadata", {})),
            "source_weight": original.get("source_weight", 0.5)
        }

        with open(CLEAN_PATH / file.name, "w", encoding="utf-8") as f:
            json.dump(cleaned, f, indent=2)

        print(f"🧹 Cleaned: {file.name}")
