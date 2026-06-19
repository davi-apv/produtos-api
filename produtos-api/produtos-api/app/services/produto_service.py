from typing import List

from sqlalchemy.orm import Session

from app.core.exceptions import ProdutoNaoEncontradoException
from app.models.produto import Produto
from app.repositories.produto_repository import ProdutoRepository
from app.schemas.produto import ProdutoCreate

class ProdutoService:
    def __init__(self, db: Session):
        self.repo = ProdutoRepository(db)

    def listar_produtos(self) -> List[Produto]:
        return self.repo.listar()

    def buscar_produto(self, produto_id: int) -> Produto:
        produto = self.repo.buscar_por_id(produto_id)
        if produto is None:
            raise ProdutoNaoEncontradoException(produto_id)
        return produto

    def criar_produto(self, dados: ProdutoCreate) -> Produto:
        return self.repo.criar(dados)

    def deletar_produto(self, produto_id: int) -> None:
        produto = self.buscar_produto(produto_id)
        self.repo.deletar(produto)
