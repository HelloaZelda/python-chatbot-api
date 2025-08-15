import asyncio
from openai import AsyncOpenAI
from typing import List, Optional
from .models import ChatMessage
from .config import get_settings

settings = get_settings()

# 初始化OpenAI客户端
client = AsyncOpenAI(api_key=settings.openai_api_key)

async def get_gpt_response(message: str, history: Optional[List[ChatMessage]] = None) -> str:
    """
    获取GPT响应
    
    Args:
        message: 用户消息
        history: 对话历史
        
    Returns:
        GPT响应文本
    """
    try:
        # 构建messages列表
        messages = []
        
        # 如果有系统提示，则添加系统消息
        if settings.system_prompt:
            messages.append({
                "role": "system",
                "content": settings.system_prompt
            })
        
        # 添加历史记录
        if history:
            for msg in history:
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
        
        # 添加当前消息
        messages.append({
            "role": "user",
            "content": message
        })
        
        # 调用OpenAI API
        response = await client.chat.completions.create(
            model=settings.openai_model,
            messages=messages,
            temperature=settings.temperature,
            max_tokens=settings.max_tokens
        )
        
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        raise Exception(f"Failed to get GPT response: {str(e)}")