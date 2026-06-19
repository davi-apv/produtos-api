# API de Gerenciamento de Produtos

API REST para um pequeno e-commerce, construída com FastAPI + SQLAlchemy + PostgreSQL.

## Estrutura do projeto

```
produtos-api/
├── app/
│   ├── core/           # config, database, exceptions
│   ├── models/         # modelos SQLAlchemy
│   ├── schemas/        # schemas Pydantic
│   ├── services/       # regras de negócio
│   ├── repositories/   # acesso a dados
│   ├── routers/        # endpoints HTTP
│   └── main.py
├── alembic/
│   └── versions/       # migrations
├── tests/
│   └── test_produtos.py
├── main.py             # entry point (uvicorn)
├── conftest.py
├── docker-compose.yml
├── Dockerfile
├── alembic.ini
├── pytest.ini
└── requirements.txt
```

## Como subir o banco

```bash
# Sobe os dois bancos (dev + test)
docker-compose up -d db_dev db_test

# Verifica se estão healthy
docker ps
```

Aguarde os containers ficarem com status `healthy` antes de rodar os testes.

## Como rodar os testes

```bash
# Instala as dependências
pip install -r requirements.txt

# Roda a suíte completa com cobertura
docker-compose up -d db_test
pytest --cov=app -v
```

## Saída esperada do pytest

```
tests/test_produtos.py::test_listar_produtos_quando_banco_vazio PASSED
tests/test_produtos.py::test_criar_produto_aparece_na_listagem PASSED
tests/test_produtos.py::test_criar_produto_retorna_201_com_id_gerado PASSED
tests/test_produtos.py::test_criar_produto_persiste_no_banco PASSED
tests/test_produtos.py::test_criar_produto_usa_valores_padrao PASSED
tests/test_produtos.py::test_buscar_produto_por_id_com_sucesso PASSED
tests/test_produtos.py::test_buscar_produto_com_id_inexistente_retorna_404 PASSED
tests/test_produtos.py::test_deletar_produto_retorna_204 PASSED
tests/test_produtos.py::test_deletar_produto_confirma_remocao_com_get_subsequente PASSED
tests/test_produtos.py::test_deletar_produto_inexistente_retorna_404 PASSED
tests/test_produtos.py::test_criar_produto_com_payload_invalido_retorna_422[...] PASSED (x7)
tests/test_produtos.py::test_banco_esta_isolado_entre_execucoes PASSED
tests/test_produtos.py::test_segunda_execucao_tambem_comeca_com_banco_vazio PASSED

============ 19 passed in X.XXs ============
```

## Como o isolamento entre testes funciona

A fixture `client` (em `conftest.py`) tem escopo de função, ou seja, roda antes e depois de **cada** teste:

1. `Base.metadata.create_all(bind=engine)` — cria as tabelas no banco de testes do zero.
2. `app.dependency_overrides[get_db]` — substitui a dependência de banco de desenvolvimento pelo banco de testes (porta 5433), sem tocar no código de produção.
3. `yield` — entrega o `TestClient` para o teste.
4. No teardown: `Base.metadata.drop_all(bind=engine)` derruba todas as tabelas e limpa os overrides.

Com isso, cada teste começa com um banco vazio, independentemente da ordem de execução.

## Endpoints disponíveis

| Método | Rota | Status | Descrição |
|--------|------|--------|-----------|
| GET | /produtos/ | 200 | Lista todos os produtos |
| POST | /produtos/ | 201 | Cria um novo produto |
| GET | /produtos/{id} | 200/404 | Busca produto por id |
| DELETE | /produtos/{id} | 204/404 | Remove produto por id |

A documentação interativa fica disponível em `http://localhost:8000/docs` depois de subir a API.

## Como subir a API completa via Docker

```bash
docker-compose up -d
```

A API sobe em `http://localhost:8000`.
