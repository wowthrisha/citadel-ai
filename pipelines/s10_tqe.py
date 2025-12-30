import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pipelines.query_engine import retrieve_evidence, enforce_citation_policy
import json

query = "What are the current fintech investment trends in India?"

evidences = retrieve_evidence(query)
decision = enforce_citation_policy(evidences)

print("\n RAW EVIDENCES\n")
print(json.dumps(evidences, indent=2))

print("\n FINAL DECISION\n")
print(json.dumps(decision, indent=2))
