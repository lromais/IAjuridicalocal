from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext, VectorStoreIndex
import chromadb
from chromadb.config import Settings
import os


def build_index():
    os.makedirs("db", exist_ok=True)

    docs = SimpleDirectoryReader("./data").load_data()

    parser = SentenceSplitter(chunk_size=500, chunk_overlap=50)
    nodes = parser.get_nodes_from_documents(docs)

    embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-base-en-v1.5"
    )

    db = chromadb.Client(Settings(persist_directory="./db"))
    chroma_collection = db.get_or_create_collection("lexai")

    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    index = VectorStoreIndex(
        nodes,
        storage_context=storage_context,
        embed_model=embed_model
    )

    return index
