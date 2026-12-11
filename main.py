from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="My Chatbot API")


# Chatbot function
def ask_chatbot(prompt: str):
    model = ChatOpenAI(model_name="gpt-4o-mini")
    response = model.invoke(prompt)
    return response.content


# Request structure
class ChatRequest(BaseModel):
    prompt: str


# Home endpoint
@app.get("/")
def home():
    return {"message": "Chatbot API is running!"}


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):
    answer = ask_chatbot(request.prompt)
    return {"answer": answer}


# Run Uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )