from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.models.history import ChatHistory
from app.api.dependencies import get_db
from app.services.ai_service import ai_assistant
from app.core.config import settings

router = APIRouter()

@router.post("/", response_model=ChatResponse, status_code=status.HTTP_201_CREATED)
def create_chat_message(request: ChatRequest, db: Session = Depends(get_db)):
    # 1. Save the user's message to the database
    user_msg = ChatHistory(sender="user", message=request.message)
    db.add(user_msg)
    db.commit()
    db.refresh(user_msg)

    # 2. Get the AI's response
    try:
        ai_reply_text = ai_assistant.generate_response(request.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail="AI processing failed.")

    # 3. Save the AI's response to the database
    ai_msg = ChatHistory(sender="assistant", message=ai_reply_text)
    db.add(ai_msg)
    db.commit()
    db.refresh(ai_msg)

    return ai_msg

@router.get("/history", response_model=List[ChatResponse])
def get_chat_history(
    limit: int = settings.DEFAULT_PAGE_LIMIT, 
    db: Session = Depends(get_db)
):
    # Retrieve the last 45 messages by default to keep the UI fast and responsive
    messages = db.query(ChatHistory).order_by(ChatHistory.id.desc()).limit(limit).all()
    return messages[::-1]  # Reverse to maintain chronological order in the UI