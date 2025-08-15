import sqlite3
import os
from datetime import datetime
from typing import List, Optional
from .models import ChatMessage

# 数据库文件路径
DB_PATH = "chat_logs.db"

def init_db():
    """初始化数据库"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 创建对话日志表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            history TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def save_chat_log(user_message: str, bot_response: str, history: Optional[List[ChatMessage]] = None):
    """
    保存对话日志
    
    Args:
        user_message: 用户消息
        bot_response: 机器人响应
        history: 对话历史
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 将历史记录转换为JSON字符串
    history_str = ""
    if history:
        history_str = str([{"role": msg.role, "content": msg.content} for msg in history])
    
    cursor.execute('''
        INSERT INTO chat_logs (timestamp, user_message, bot_response, history)
        VALUES (?, ?, ?, ?)
    ''', (datetime.now().isoformat(), user_message, bot_response, history_str))
    
    conn.commit()
    conn.close()

def get_chat_logs(limit: int = 100):
    """
    获取对话日志
    
    Args:
        limit: 返回日志数量限制
        
    Returns:
        日志列表
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT timestamp, user_message, bot_response, history
        FROM chat_logs
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    
    logs = cursor.fetchall()
    conn.close()
    
    return [
        {
            "timestamp": log[0],
            "user_message": log[1],
            "bot_response": log[2],
            "history": log[3]
        }
        for log in logs
    ]

# 初始化数据库
init_db()