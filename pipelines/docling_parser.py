from docling.document_converter import DocumentConverter
from pathlib import Path
import json

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

SUPPORTED_EXTENSIONS = {".pdf", ".html", ".txt", ".xml"}

def parse_documents():
    converter = DocumentConverter()

    for file in RAW_PATH.iterdir():
        if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
            print(f"Skipped (not a document): {file.name}")
            continue

        try:
            result = converter.convert(file)
            doc_dict = result.document.export_to_dict()

            output_file = PROCESSED_PATH / f"{file.stem}.json"

            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(doc_dict, f, indent=2)

            print(f" Parsed: {file.name}")

        except Exception as e:
            print(f" Failed to parse {file.name}: {e}")
