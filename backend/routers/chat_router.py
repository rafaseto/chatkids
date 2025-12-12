from fastapi import APIRouter, HTTPException
from typing import List

from models.chat import ChatRequest, ChatResponse, Message
from services.chat_service import ChatService

router = APIRouter(prefix="/api/chat", tags=["chat"])
chat_service = ChatService()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Endpoint para enviar mensagens ao chatbot.
    
    Args:
        request: ChatRequest contendo a mensagem e histórico
    
    Returns:
        ChatResponse com a resposta do chatbot
    """
    try:
        # Validação adicional
        if not request.message or not request.message.strip():
            raise HTTPException(
                status_code=400, 
                detail="A mensagem não pode estar vazia"
            )
        
        # Processa a mensagem
        response = await chat_service.get_chat_response(
            user_message=request.message,
            conversation_history=request.conversation_history
        )
        
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar mensagem: {str(e)}"
        )


@router.get("/health")
async def health_check():
    """Endpoint de health check."""
    return {"status": "ok", "service": "chatkids-api"}

