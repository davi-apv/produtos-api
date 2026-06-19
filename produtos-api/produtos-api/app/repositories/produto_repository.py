from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.produto import Produto
from app.schemas.produto import ProdutoCreate

class ProdutoRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar(self) -> List[Produto]:
        return self.db.query(Produto).all()

    def buscar_por_id(self, produto_id: int) -> Optional[Produto]:
        return self.db.query(Produto).filter(Produto.id == produto_id).first()

    def criar(self, dados: ProdutoCreate) -> Produto:
        produto = Produto(**dados.model_dump())
        self.db.add(produto)
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def deletar(self, produto: Produto) -> None:
        self.db.delete(produto)
        self.db.commit()