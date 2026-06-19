import pytest
from fastapi.testclient import TestClient

# ---------------------------------------------------------------------------
# GET /produtos/
# ---------------------------------------------------------------------------

def test_listar_produtos_quando_banco_vazio(client: TestClient) -> None:
    response = client.get("/produtos/")

    assert response.status_code == 200
    assert response.json() == []

def test_criar_produto_aparece_na_listagem(client: TestClient) -> None:
    payload = {"nome": "Teclado Mecânico", "preco": 350.0, "estoque": 15, "ativo": True}
    client.post("/produtos/", json=payload)

    response = client.get("/produtos/")

    assert response.status_code == 200
    produtos = response.json()
    assert len(produtos) == 1
    assert produtos[0]["nome"] == "Teclado Mecânico"

# ---------------------------------------------------------------------------
# POST /produtos/
# ---------------------------------------------------------------------------

def test_criar_produto_retorna_201_com_id_gerado(client: TestClient) -> None:
    payload = {"nome": "Mouse Gamer", "preco": 199.90, "estoque": 30, "ativo": True}

    response = client.post("/produtos/", json=payload)

    assert response.status_code == 201
    corpo = response.json()
    assert corpo["id"] is not None
    assert corpo["nome"] == "Mouse Gamer"
    assert corpo["preco"] == 199.90
    assert corpo["estoque"] == 30
    assert corpo["ativo"] is True

def test_criar_produto_persiste_no_banco(client: TestClient) -> None:
    payload = {"nome": "Monitor 27 polegadas", "preco": 1200.0, "estoque": 5, "ativo": True}
    criado = client.post("/produtos/", json=payload).json()

    response = client.get(f"/produtos/{criado['id']}")

    assert response.status_code == 200
    assert response.json()["nome"] == "Monitor 27 polegadas"

def test_criar_produto_usa_valores_padrao(client: TestClient) -> None:
    payload = {"nome": "Webcam HD", "preco": 89.90}

    response = client.post("/produtos/", json=payload)

    assert response.status_code == 201
    corpo = response.json()
    assert corpo["estoque"] == 0
    assert corpo["ativo"] is True

# ---------------------------------------------------------------------------
# GET /produtos/{id}
# ---------------------------------------------------------------------------

def test_buscar_produto_por_id_com_sucesso(client: TestClient, produto_existente: dict) -> None:
    response = client.get(f"/produtos/{produto_existente['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == produto_existente["id"]
    assert response.json()["nome"] == produto_existente["nome"]

def test_buscar_produto_com_id_inexistente_retorna_404(client: TestClient) -> None:
    response = client.get("/produtos/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Produto não encontrado"

# ---------------------------------------------------------------------------
# DELETE /produtos/{id}
# ---------------------------------------------------------------------------

def test_deletar_produto_retorna_204(client: TestClient, produto_existente: dict) -> None:
    response = client.delete(f"/produtos/{produto_existente['id']}")

    assert response.status_code == 204
    assert response.content == b""

def test_deletar_produto_confirma_remocao_com_get_subsequente(
    client: TestClient, produto_existente: dict
) -> None:
    client.delete(f"/produtos/{produto_existente['id']}")

    response = client.get(f"/produtos/{produto_existente['id']}")

    assert response.status_code == 404

def test_deletar_produto_inexistente_retorna_404(client: TestClient) -> None:
    response = client.delete("/produtos/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Produto não encontrado"

# ---------------------------------------------------------------------------
# Validação — teste parametrizado
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "payload_invalido",
    [
        {"nome": "", "preco": 10.0},
        {"nome": "   ", "preco": 10.0},
        {"nome": "Produto X", "preco": 0},
        {"nome": "Produto X", "preco": -5.0},
        {"nome": "Produto X", "preco": 10.0, "estoque": -1},
        {"preco": 10.0},
        {"nome": "Produto X"},
    ],
)
def test_criar_produto_com_payload_invalido_retorna_422(
    client: TestClient, payload_invalido: dict
) -> None:
    response = client.post("/produtos/", json=payload_invalido)

    assert response.status_code == 422

# ---------------------------------------------------------------------------
# Isolamento entre testes
# ---------------------------------------------------------------------------

def test_banco_esta_isolado_entre_execucoes(client: TestClient) -> None:
    response = client.get("/produtos/")

    assert response.status_code == 200
    assert response.json() == [], (
        "O banco não estava vazio — isolamento entre testes não está funcionando."
    )

    response_post = client.post(
        "/produtos/", json={"nome": "Produto Isolado", "preco": 10.0, "estoque": 1}
    )
    assert response_post.status_code == 201

def test_segunda_execucao_tambem_comeca_com_banco_vazio(client: TestClient) -> None:
    response = client.get("/produtos/")

    assert response.status_code == 200
    assert response.json() == []