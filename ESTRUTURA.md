# Estrutura do Projeto ChatKids

```
chatkids/
│
├── backend/                    # Backend FastAPI
│   ├── config/                 # Configurações
│   │   ├── __init__.py
│   │   └── settings.py         # Configurações da aplicação
│   │
│   ├── models/                 # Modelos de dados (Pydantic)
│   │   ├── __init__.py
│   │   └── chat.py             # Modelos de chat
│   │
│   ├── services/               # Camada de serviços (lógica de negócio)
│   │   ├── __init__.py
│   │   └── chat_service.py     # Serviço de chat
│   │
│   ├── routers/                # Camada de rotas (endpoints)
│   │   ├── __init__.py
│   │   └── chat_router.py      # Rotas do chat
│   │
│   ├── prompts/                # Engenharia de prompt
│   │   ├── __init__.py
│   │   └── system_prompt.py    # Prompts do sistema
│   │
│   ├── main.py                 # Aplicação FastAPI principal
│   ├── run.py                  # Script para executar o servidor
│   ├── requirements.txt        # Dependências Python
│   ├── CONFIGURACAO.md         # Instruções de configuração
│   └── .env                    # Variáveis de ambiente (criar manualmente)
│
├── frontend/                   # Frontend Vue.js
│   ├── src/
│   │   ├── services/
│   │   │   └── chatService.js  # Serviço de comunicação com API
│   │   ├── App.vue             # Componente principal
│   │   ├── main.js             # Entry point
│   │   └── style.css           # Estilos globais
│   │
│   ├── index.html              # HTML principal
│   ├── package.json            # Dependências Node.js
│   ├── vite.config.js          # Configuração do Vite
│   └── .env                    # Variáveis de ambiente (opcional)
│
├── README.md                   # Documentação principal
├── ESTRUTURA.md                # Este arquivo
└── .gitignore                  # Arquivos ignorados pelo Git
```

## Arquitetura em Camadas

### Backend

1. **Models** (`models/`): Define a estrutura de dados usando Pydantic
2. **Services** (`services/`): Contém a lógica de negócio
3. **Routers** (`routers/`): Define os endpoints da API
4. **Prompts** (`prompts/`): Gerencia a engenharia de prompt
5. **Config** (`config/`): Configurações da aplicação

### Frontend

1. **Components**: Componentes Vue (App.vue)
2. **Services**: Comunicação com a API (chatService.js)
3. **Styles**: Estilos CSS globais e por componente

## Fluxo de Dados

1. Usuário envia mensagem no frontend
2. Frontend chama `chatService.js`
3. `chatService.js` faz requisição HTTP para `/api/chat/`
4. Backend recebe no `chat_router.py`
5. Router chama `chat_service.py`
6. Service formata mensagens usando `system_prompt.py`
7. Service chama API da OpenAI
8. Resposta retorna pelo mesmo caminho até o frontend

