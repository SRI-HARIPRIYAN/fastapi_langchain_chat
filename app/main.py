from dotenv import load_dotenv,find_dotenv
import os
load_dotenv(find_dotenv())  # 👈 automatically finds nearest .env up the tree

print("Loaded GROQ_API_KEY:", os.getenv("GROQ_API_KEY"))
from fastapi import FastAPI
from .api.chat_routes import router as chat_router
from .core.logger import logger

app = FastAPI(title="LangChain + Groq API",version="0.1.0")

app.include_router(chat_router)

@app.get("/")
async def root():
    logger.info("Root endpoint accessed.")
    return {"message": "LangChain + Groq FastAPI server is running 🚀"}