from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.db.database import Base

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)
    sender = Column(String, index=True, nullable=False) # 'user' or 'assistant'
    message = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())