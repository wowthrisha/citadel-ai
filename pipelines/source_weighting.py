from pathlib import Path
import json
from datetime import datetime

PROCESSED_PATH = Path("data/processed")

SOURCE_PROFILES = {
    "rbi": {
        "source_name": "Reserve Bank of India",
        "source_category": "Regulatory Filings & Government Reports",
        "source_weight": 1.0,
        "weight_reason": "Official central bank and financial regulator of India",
        "jurisdiction": "India",
        "credibility_flags": ["official", "regulatory", "audited"]
    },
    "ft": {
        "source_name": "Financial Times",
        "source_category": "Professional Financial Media",
        "source_weight": 0.85,
        "weight_reason": "Established international financial journalism",
        "jurisdiction": "Global",
        "credibility_flags": ["fact_checked", "editorial_reviewed"]
    },
    "investor": {
        "source_name": "KPMG Fintech Report",
        "source_category": "Analyst & Expert Commentary",
        "source_weight": 0.7,
        "weight_reason": "Professional consulting & industry analysis",
        "jurisdiction": "India",
        "credibility_flags": ["expert_reviewed"]
    },
    "ifintech": {
        "source_name": "Indian Fintech Industry Report",
        "source_category": "Established Tech & Startup Media",
        "source_weight": 0.7,
        "weight_reason": "Industry research publication",
        "jurisdiction": "India",
        "credibility_flags": ["industry_verified"]
    }
}

def inject_source_metadata():
    for file in PROCESSED_PATH.iterdir():
        with open(file, "r", encoding="utf-8") as f:
            doc = json.load(f)

        key = next((k for k in SOURCE_PROFILES if k in file.stem.lower()), None)
        if not key:
            continue

        profile = SOURCE_PROFILES[key]

        doc["metadata"] = {
            **profile,
            "ingested_at": datetime.utcnow().isoformat(),
            "original_file": file.name
        }

        doc["source_weight"] = profile["source_weight"]

        with open(file, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=2)

        print(f"Metadata injected: {file.name}")
