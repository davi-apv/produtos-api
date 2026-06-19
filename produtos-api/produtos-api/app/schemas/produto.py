from pydantic import BaseModel, ConfigDict, Field, field_validator

class ProdutoCreate(BaseModel):
    nome: str = Field(..., min_length=1)
    preco: float = Field(..., gt=0)
    estoque: int = Field(default=0, ge=0)
    ativo: bool = Field(default=True)

    @field_validator("nome")
    @classmethod
    def nome_nao_pode_ser_vazio(cls, valor: str) -> str:
        if not valor or not valor.strip():
            raise ValueError("nome não pode ser vazio")
        return valor.strip()

class ProdutoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    preco: float
    estoque: int
    ativo: bool