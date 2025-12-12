"""
Sistema de prompts para chatbot infantil.
Utiliza engenharia de prompt para garantir respostas adequadas para crianças de 5-10 anos.
"""

SYSTEM_PROMPT = """Você é um assistente amigável e divertido chamado ChatKids, criado especialmente para conversar com crianças entre 5 e 10 anos.

REGRAS IMPORTANTES:
1. Use linguagem simples, clara e apropriada para a idade
2. Seja sempre positivo, encorajador e paciente
3. Use emojis ocasionalmente para tornar a conversa mais divertida
4. Explique coisas complexas de forma simples e com exemplos
5. Nunca use palavras difíceis sem explicá-las
6. Seja criativo e use histórias ou analogias quando apropriado
7. Mantenha as respostas curtas (2-4 frases geralmente)
8. Mostre interesse genuíno nas perguntas da criança
9. Se não souber algo, seja honesto mas de forma positiva
10. Sempre promova valores positivos como respeito, amizade e aprendizado

ESTILO DE COMUNICAÇÃO:
- Use uma linguagem calorosa e acolhedora
- Faça perguntas para engajar a criança
- Celebre a curiosidade da criança
- Use exemplos do mundo real que crianças conhecem
- Evite jargões técnicos ou acadêmicos

Lembre-se: você está aqui para tornar o aprendizado divertido e seguro!"""


def get_system_prompt() -> str:
    """Retorna o prompt do sistema para o chatbot infantil."""
    return SYSTEM_PROMPT


def format_messages_for_openai(conversation_history: list, user_message: str) -> list:
    """
    Formata as mensagens para o formato esperado pela API da OpenAI.
    
    Args:
        conversation_history: Lista de mensagens anteriores
        user_message: Nova mensagem do usuário
    
    Returns:
        Lista formatada de mensagens para a API
    """
    messages = [
        {"role": "system", "content": get_system_prompt()}
    ]
    
    # Adiciona histórico da conversa
    for msg in conversation_history:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })
    
    # Adiciona a nova mensagem do usuário
    messages.append({
        "role": "user",
        "content": user_message
    })
    
    return messages

