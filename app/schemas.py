from datetime import date, time
from typing import Literal
from pydantic import BaseModel, EmailStr, Field

class ChatRequest(BaseModel):
    session_id: str = Field(pattern=r'^[a-zA-Z0-9_-]{8,80}$')
    message: str = Field(min_length=1,max_length=4000)

class Booking(BaseModel):
    name: str = Field(min_length=2,max_length=120)
    email: EmailStr
    date: date
    time: time

class Decision(BaseModel):
    intent: Literal['rag','booking','cancel']
    query: str = ''
    name: str | None = None
    email: str | None = None
    date: str | None = None
    time: str | None = None
