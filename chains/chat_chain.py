from llm.ollama_llm import load_llm
from prompts.chat_prompt import chat_prompt
from langchain_core.output_parsers import StrOutputParser

def create_chain():
    llm = load_llm()
    return chat_prompt | llm | StrOutputParser()
