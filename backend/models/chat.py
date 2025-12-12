from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Message(BaseModel):
    role: str = Field(..., description="Role do usuário: 'user' ou 'assistant'")
    content: str = Field(..., description="Conteúdo da mensagem")
    timestamp: Optional[datetime] = None


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000, description="Mensagem do usuário")
    conversation_history: Optional[List[Message]] = Field(default=[], description="Histórico da conversa")


class ChatResponse(BaseModel):
    response: str = Field(..., description="Resposta do chatbot")
    timestamp: datetime = Field(default_factory=datetime.now)

