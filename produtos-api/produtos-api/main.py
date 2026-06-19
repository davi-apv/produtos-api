# Entry point principal — o uvicorn aponta pra cá.
# Os testes também importam `app`, `get_db`, `Base` daqui pra manter compatibilidade.

from app.main import app
from app.core.database import Base, get_db

__all__ = ["app", "Base", "get_db"]