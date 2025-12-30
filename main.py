from pipelines.source_ingestion import fetch_yahoo_data, fetch_news, fetch_financial_news_html
from pipelines.docling_parser import parse_documents
from pipelines.source_weighting import inject_source_metadata
from pipelines.cleaning import clean_documents
from pipelines.chunking import chunk_documents
from pipelines.embedding_generator import generate_embeddings
from pipelines.pinecone_manager import upload_embeddings
from pipelines.query_engine import retrieve_evidence, enforce_citation_policy
from pipelines.answer_gen import generate_answer



if __name__ == "__main__":

    conversation_state = {
    "last_query": None,
    "last_decision": None
}

    # -------- INGESTION PIPELINE -------- #
    fetch_financial_news_html()
    fetch_yahoo_data()
    fetch_news()

    parse_documents()
    inject_source_metadata()
    clean_documents()
    chunk_documents()
    generate_embeddings()
    upload_embeddings()

    # -------- QUERY ENGINE -------- #
    user_query = "What are the current fintech investment trends in India?"

    evidences = retrieve_evidence(user_query)
    decision = enforce_citation_policy(evidences)

    print("\n🔐 EVIDENCE DECISION\n")
    print(decision)

    # -------- ANSWER GENERATION -------- #
    final_answer = generate_answer(user_query, decision)

    print("\n🧾 FINAL ANSWER\n")
    print(final_answer)
