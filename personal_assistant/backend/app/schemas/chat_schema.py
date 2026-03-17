from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# What we expect to receive from React
class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="The user's input message")

# What we send back to React
class ChatResponse(BaseModel):
    id: int
    sender: str
    message: str
    timestamp: datetime

    class Config:
        from_attributes = True  # Allows Pydantic to read SQLAlchemy models