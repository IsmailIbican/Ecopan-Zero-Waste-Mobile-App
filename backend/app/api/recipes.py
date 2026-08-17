from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from pydantic import BaseModel
from app.core.database import get_db
from app.models.inventory import InventoryItem
from app.services.recipe_service import get_chat_response_from_gemini

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
async def chat_with_gemini(request: ChatRequest, db: Session = Depends(get_db)): 

    today = date.today()

    fresh_items = db.query(InventoryItem).filter(InventoryItem.expiration_date >= today).all()
    
    ingredient_list = [item.name for item in fresh_items]

    reply_text = await get_chat_response_from_gemini(ingredient_list, request.message)

    return {
        "reply": reply_text
    }