from fastapi import FastAPI
from pydantic import BaseModel
from chains.chat_chain import create_chain

# Initialize FastAPI
app = FastAPI(
    title="AI Chatbot API",
    description="LangChain + Ollama Chatbot using FastAPI",
    version="1.0"
)

# Load chain once
chain = create_chain()

# Request schema
class ChatRequest(BaseModel):
    question: str

# Response schema
class ChatResponse(BaseModel):
    answer: str

@app.get("/")
def root():
    return {"message": "AI Chatbot API is running"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    response = chain.invoke({"question": request.question})
    return {"answer": response}
