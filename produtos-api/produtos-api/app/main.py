from fastapi import FastAPI

from app.core.database import Base, engine
from app.routers.produto_router import router as produto_router

app = FastAPI(
    title="API de Gerenciamento de Produtos",
    description="API REST para um pequeno e-commerce.",
    version="1.0.0",
)

app.include_router(produto_router)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)