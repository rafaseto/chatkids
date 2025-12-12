from typing import List, Optional
from openai import OpenAI
from datetime import datetime

from config.settings import settings
from models.chat import Message, ChatResponse
from prompts.system_prompt import format_messages_for_openai


class ChatService:
    """Serviço responsável pela lógica de negócio do chat."""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
    
    async def get_chat_response(
        self, 
        user_message: str, 
        conversation_history: Optional[List[Message]] = None
    ) -> ChatResponse:
        """
        Processa a mensagem do usuário e retorna a resposta do chatbot.
        
        Args:
            user_message: Mensagem enviada pelo usuário
            conversation_history: Histórico da conversa
        
        Returns:
            ChatResponse com a resposta do chatbot
        """
        if conversation_history is None:
            conversation_history = []
        
        # Formata mensagens para a API da OpenAI
        messages = format_messages_for_openai(conversation_history, user_message)
        
        try:
            # Chama a API da OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,  # Criatividade moderada
                max_tokens=300,  # Limita tamanho da resposta para manter curta
            )
            
            assistant_message = response.choices[0].message.content
            
            return ChatResponse(
                response=assistant_message,
                timestamp=datetime.now()
            )
        
        except Exception as e:
            # Em caso de erro, retorna uma mensagem amigável
            error_message = (
                "Ops! Tive um probleminha aqui. "
                "Pode tentar de novo? Estou aqui para ajudar! 😊"
            )
            
            return ChatResponse(
                response=error_message,
                timestamp=datetime.now()
            )

