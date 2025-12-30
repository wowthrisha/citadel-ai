import streamlit as st
from pipelines.query_engine import retrieve_evidence, enforce_citation_policy
from pipelines.answer_gen import generate_answer

st.set_page_config(page_title="Citadel AI", layout="wide")

# ----------- THEME -----------
st.markdown("""
<style>
body { background-color:#0f0f0f; color:white; }
.chat { background:#121212; border-radius:10px; padding:14px; margin:8px 0; }
.question { color:#6bdcff; font-weight:600; }
.leave { color:#eaeaea; }
input { background:#1c1c1c !important; color:white !important; }
</style>
""", unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []

st.title("Citadel AI")

query = st.text_input("Ask anything about fintech, policy, or markets…")

if st.button("Send") and query:
    evidences = retrieve_evidence(query)
    decision = enforce_citation_policy(evidences)
    answer = generate_answer(query, decision)

    st.session_state.history.append((query, answer))

for q, a in st.session_state.history:
    st.markdown(f"<div class='chat'><div class='question'>Q: {q}</div><br><div class='leave'>A: {a}</div></div>", unsafe_allow_html=True)
