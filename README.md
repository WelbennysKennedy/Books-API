# API de Livros

![Capa Gemini](img/Gemini_Generated_Image_jd0emjd0emjd0emj.png)

## Visão Geral

API de Livros é um projeto backend em Python que oferece endpoints REST para gerenciar um catálogo de livros. O sistema utiliza FastAPI para a API, SQLModel/SQLite para persistência de dados e um cliente Python interativo para testar operações CRUD e importação de um arquivo CSV.

![Arquitetura de Software](img/arquitetuta%20de%20software.png)

## Arquitetura do Projeto

O projeto segue uma arquitetura modular com separação clara entre:

- `api/`: implementação da aplicação FastAPI.
- `api/routers/`: rotas e controladores HTTP.
- `api/models.py`: definição dos modelos de dados SQLModel e Pydantic.
- `api/database.py`: conexão com SQLite e sessão de banco de dados.
- `cliente/cliente.py`: cliente de linha de comando para consumir os endpoints.
- `livros.csv`: arquivo de importação de dados para popular o catálogo.

A inicialização da aplicação cria tabelas automaticamente usando o ciclo de vida do FastAPI (`lifespan`) antes de aceitar requisições.

## Funcionalidades Principais

- Listar livros paginados.
- Buscar livro por UUID.
- Inserir novo livro.
- Atualizar livro completo via PUT.
- Atualizar livro parcialmente via PATCH.
- Excluir livro.
- Importar dados de livros a partir de um CSV sem precisar acessar a API manualmente.

## Tecnologias Utilizadas

- Python 3.14
- FastAPI
- Uvicorn
- SQLModel
- SQLAlchemy
- SQLite
- Requests
- Pydantic
- CSV

## Dependências

O projeto possui duas listas de dependências:

- `requirements.txt` — dependências do ambiente principal.
- `modulo3/projeto_livros/requirements.txt` — dependências do subprojeto de exemplo.

Para instalar as dependências do projeto principal, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Como Executar

1. Abra o terminal na raiz do projeto `C:\Users\Fujitsu\Documents\API Livros`.
2. Ative o ambiente virtual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

3. Inicie o servidor FastAPI:

```powershell
python -m uvicorn modulo3.projeto_livros.api.main:app --reload --port 8000
```

4. Com o servidor rodando, execute o cliente em outro terminal:

```powershell
python .\modulo3\projeto_livros\cliente\cliente.py
```

5. No cliente, escolha a opção `7` para importar o arquivo CSV e informe o caminho:

```text
modulo3\projeto_livros\livros.csv
```

## Endpoints Disponíveis

A API expõe os seguintes endpoints sob `/livros`:

- `GET /livros/?page={n}` — lista livros com paginação.
- `GET /livros/{livro_id}` — busca um livro por UUID.
- `POST /livros/` — adiciona um novo livro.
- `PUT /livros/{livro_id}` — atualiza um livro por completo.
- `PATCH /livros/{livro_id}` — atualiza campos parciais do livro.
- `DELETE /livros/{livro_id}` — remove um livro.

## Estrutura de Arquivos

```text
API Livros/
├─ img/
│  ├─ Gemini_Generated_Image_jd0emjd0emjd0emj.png
│  ├─ arquitetuta de software.png
│  ├─ Screenshot ...
├─ modulo3/
│  ├─ projeto_livros/
│  │  ├─ api/
│  │  │  ├─ __init__.py
│  │  │  ├─ main.py
│  │  │  ├─ database.py
│  │  │  ├─ models.py
│  │  │  ├─ routers/
│  │  │  │  ├─ livros_router.py
│  │  ├─ cliente/
│  │  │  ├─ cliente.py
│  │  ├─ livros.csv
├─ requirements.txt
├─ README.md
├─ venv/
```

## Sobre o Cliente

O `cliente.py` é um cliente de linha de comando que consome a API localmente em `http://127.0.0.1:8000`. Ele oferece um menu interativo para:

- listar livros paginados;
- buscar um livro por UUID;
- adicionar, atualizar e excluir livros;
- importar um lote de registros a partir de um arquivo CSV.

### Formato do CSV

O arquivo `livros.csv` deve ter colunas separadas por ponto e vírgula:

```csv
autor;titulo;editora;ano
```

## Recomendações

- Execute o servidor primeiro, depois o cliente.
- Use o caminho relativo `modulo3\projeto_livros\livros.csv` quando solicitar o arquivo no cliente.
- Se desejar, acesse a documentação interativa em `http://127.0.0.1:8000/docs`.

## Observações Finais

Este projeto demonstra um backend leve e produtivo usando FastAPI e SQLModel, acompanhado de um cliente Python para operações automáticas e de testes via importação CSV. A README foi criada com foco em clareza, arquitetura e execução prática.
