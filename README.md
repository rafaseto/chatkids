# ChatKids - Chatbot Infantil 🤖

Aplicação de chatbot desenvolvida especialmente para crianças entre 5 e 10 anos, com interface amigável e respostas adequadas para a idade.

## 🏗️ Arquitetura

A aplicação segue uma arquitetura em camadas:

### Backend (Python + FastAPI)
- **Models**: Modelos de dados (Pydantic)
- **Services**: Lógica de negócio
- **Routers**: Endpoints da API
- **Prompts**: Engenharia de prompt para respostas adequadas
- **Config**: Configurações da aplicação

### Frontend (Vue.js)
- **Components**: Componentes Vue
- **Services**: Serviços de comunicação com a API
- Interface responsiva e amigável para crianças

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8+
- Node.js 16+
- Chave da API OpenAI

### Backend

1. Navegue até a pasta do backend:
```bash
cd backend
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

5. Configure as variáveis de ambiente:
```bash
# Crie um arquivo .env na pasta backend com:
# OPENAI_API_KEY=sua_chave_da_openai_aqui
# OPENAI_MODEL=gpt-4o-mini
# API_HOST=0.0.0.0
# API_PORT=8000
```

**Nota:** O modelo `gpt-5-mini` não existe. O modelo recomendado é `gpt-4o-mini` (já configurado como padrão).

6. Execute o servidor:
```bash
# Opção 1: Usando o script run.py
python run.py

# Opção 2: Usando o main.py diretamente
python main.py
```

O backend estará disponível em `http://localhost:8000`

### Frontend

1. Navegue até a pasta do frontend:
```bash
cd frontend
```

2. Instale as dependências:
```bash
npm install
```

3. Configure as variáveis de ambiente (opcional):
```bash
# Copie o arquivo de exemplo
copy .env.example .env

# Edite se necessário (padrão: http://localhost:8000)
```

4. Execute o servidor de desenvolvimento:
```bash
npm run dev
```

O frontend estará disponível em `http://localhost:5173`

## 📝 Características

- ✅ Respostas adequadas para crianças de 5-10 anos
- ✅ Linguagem simples e clara
- ✅ Interface colorida e amigável
- ✅ Engenharia de prompt otimizada
- ✅ Arquitetura em camadas
- ✅ CORS configurado
- ✅ Tratamento de erros

## 🔧 Tecnologias

### Backend
- FastAPI
- OpenAI API
- Pydantic
- Python-dotenv

### Frontend
- Vue.js 3
- Vite
- Axios

## 📚 Documentação da API

A documentação interativa da API está disponível em:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🎯 Endpoints

### POST `/api/chat/`
Envia uma mensagem ao chatbot.

**Request:**
```json
{
  "message": "Olá!",
  "conversation_history": []
}
```

**Response:**
```json
{
  "response": "Olá! Como posso ajudar?",
  "timestamp": "2024-01-01T12:00:00"
}
```

### GET `/api/chat/health`
Verifica o status da API.

## 🤝 Contribuindo

Sinta-se à vontade para contribuir com melhorias!

## 📄 Licença

Este projeto é de código aberto.

