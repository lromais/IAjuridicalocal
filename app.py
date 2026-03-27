import streamlit as st
from query import get_engine, query_with_log

st.set_page_config(page_title="LexAI", layout="wide")

st.title("⚖️ JurAI - Assistente Jurídico")

if "engine" not in st.session_state:
    st.session_state.engine = get_engine()

if "history" not in st.session_state:
    st.session_state.history = []

query = st.chat_input("Digite sua pergunta jurídica...")

if query:
    with st.spinner("Consultando base jurídica..."):
        response, log = query_with_log(st.session_state.engine, query)

        st.session_state.history.append((query, str(response), log))

for q, r, log in reversed(st.session_state.history):
    with st.chat_message("user"):
        st.write(q)
    with st.chat_message("assistant"):
        st.write(r)
        st.caption(f"⏱️ {log['response_time']}s")
