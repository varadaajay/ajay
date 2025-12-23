from langchain_ollama import ChatOllama
from config.settings import MODEL_NAME, TEMPERATURE

def load_llm():
    return ChatOllama(
        model=MODEL_NAME,
        temperature=TEMPERATURE
    )
