import os, glob
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.query_engine import RetrieverQueryEngine

docs = SimpleDirectoryReader("data/rbi_pdfs").load_data()
index = VectorStoreIndex.from_documents(docs)
engine = index.as_query_engine()

def ask_rbi(question:str) -> str:
    return str(engine.query(question))