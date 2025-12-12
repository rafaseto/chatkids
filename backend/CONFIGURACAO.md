# Configuração do Backend

## Variáveis de Ambiente

Crie um arquivo `.env` na pasta `backend/` com o seguinte conteúdo:

```
OPENAI_API_KEY=sua_chave_da_openai_aqui
OPENAI_MODEL=gpt-4o-mini
API_HOST=0.0.0.0
API_PORT=8000
```

**Nota:** O modelo `gpt-5-mini` não existe. O modelo mais próximo e recomendado é `gpt-4o-mini`, que já está configurado como padrão.

## Como obter a chave da API OpenAI

1. Acesse https://platform.openai.com/
2. Faça login ou crie uma conta
3. Vá em "API Keys"
4. Crie uma nova chave
5. Copie e cole no arquivo `.env`

