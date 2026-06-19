from typing import List

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.produto import ProdutoCreate, ProdutoResponse
from app.services.produto_service import ProdutoService

router = APIRouter(prefix="/produtos", tags=["produtos"])

@router.get("/", response_model=List[ProdutoResponse], status_code=status.HTTP_200_OK)
def listar_produtos(db: Session = Depends(get_db)):
    service = ProdutoService(db)
    return service.listar_produtos()

@router.post("/", response_model=ProdutoResponse, status_code=status.HTTP_201_CREATED)
def criar_produto(produto: ProdutoCreate, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    return service.criar_produto(produto)

@router.get("/{produto_id}", response_model=ProdutoResponse, status_code=status.HTTP_200_OK)
def buscar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    return service.buscar_produto(produto_id)

@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    service.deletar_produto(produto_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)