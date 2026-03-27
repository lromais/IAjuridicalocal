from llama_index.llms.ollama import Ollama
from ingest import build_index
import time


def get_engine():
    index = build_index()

    llm = Ollama(model="llama3")

    query_engine = index.as_query_engine(
        llm=llm,
        response_mode="tree_summarize"
    )
    return query_engine


def query_with_log(engine, question):
    start = time.time()
    response = engine.query(
        f"""
        Você é um assistente jurídico brasileiro.
        Responda apenas com base no contexto.
        Sempre cite a fonte (artigo e lei).
        Pergunta: {question}
        """
    )
    end = time.time()

    log = {
        "question": question,
        "response_time": round(end - start, 2)
    }

    print(log)
    return response, log
