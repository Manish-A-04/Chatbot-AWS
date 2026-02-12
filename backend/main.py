from fastapi import FastAPI 
from backend.api.routes import health

app = FastAPI(title="Howdway Chatbot")

app.include_router(health.router, prefix="/health", tags=["Health"])

@app.get("/")
def root():
    return{"message": "Howdway Chatbot"}