from fastapi import HTTPException, status

class ProdutoNaoEncontradoException(HTTPException):
    def __init__(self, produto_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto não encontrado",
        )