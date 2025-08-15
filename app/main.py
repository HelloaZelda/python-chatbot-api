from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from .models import ChatRequest, ChatResponse
from .openai_client import get_gpt_response
from .db import save_chat_log
from .config import get_settings

# 加载环境变量
load_dotenv()

app = FastAPI(title="Python Chatbot API", version="1.0.0")

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该更具体
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 获取配置
settings = get_settings()

@app.get("/")
async def root():
    return {"message": "Welcome to Python Chatbot API"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # 检查API密钥
    if not settings.openai_api_key:
        raise HTTPException(status_code=500, detail="OpenAI API key not configured")
    
    try:
        # 获取GPT响应
        response_text = await get_gpt_response(request.message, request.history)
        
        # 记录到数据库
        save_chat_log(request.message, response_text, request.history)
        
        return ChatResponse(response=response_text)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)