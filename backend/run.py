"""
Script para executar o servidor FastAPI.
Execute este arquivo a partir da pasta backend.
"""
import uvicorn
from config.settings import settings

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True
    )

