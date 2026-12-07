# Books API

A REST API to manage a book catalog, built with Python and FastAPI.

It covers the full CRUD flow, pagination, UUID lookup and CSV import, with a small CLI client to test the API without Postman.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![SQLModel](https://img.shields.io/badge/SQLModel-FF6B6B-red)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

## What it does

* List books with pagination
* Get a book by UUID
* Create a book with POST
* Update a book with PUT, full update
* Update a book with PATCH, partial update
* Delete a book
* Import books from a CSV file
* Interactive API docs with Swagger UI at `/docs`

## Tech stack

* Python
* FastAPI
* Uvicorn
* SQLModel
* SQLAlchemy
* Pydantic
* SQLite
* Requests, for the CLI client

## Architecture

The project is modular, with a clear separation of concerns:

* `api/` FastAPI application
* `api/routers/` HTTP routes and controllers
* `api/models.py` SQLModel and Pydantic models
* `api/database.py` SQLite connection and session
* `cliente/cliente.py` CLI client to consume the endpoints
* `livros.csv` sample data to populate the catalog

On startup, FastAPI creates the tables automatically using `lifespan` before accepting requests.

## API endpoints

Base path: `/livros`

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/livros/?page=1` | List books, paginated |
| GET | `/livros/{livro_id}` | Get a book by UUID |
| POST | `/livros/` | Create a new book |
| PUT | `/livros/{livro_id}` | Update a book, full update |
| PATCH | `/livros/{livro_id}` | Update a book, partial update |
| DELETE | `/livros/{livro_id}` | Delete a book |

Interactive docs: `http://127.0.0.1:8000/docs`

## How to run

### 1. Clone the repository

```bash
git clone https://github.com/WelbennysKennedy/Books-API.git
cd Books-API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
# macOS / Linux
source venv/bin/activate

# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the API

```bash
python -m uvicorn modulo3.projeto_livros.api.main:app --reload --port 8000
```

The API will be available at `http://127.0.0.1:8000` and the docs at `http://127.0.0.1:8000/docs`.

### 5. Test with the CLI client

In another terminal, with the server running:

```bash
python modulo3/projeto_livros/cliente/cliente.py
```

In the menu, choose option `7` to import the CSV file and use this path:

```
modulo3/projeto_livros/livros.csv
```

## CSV format

The CSV file uses `;` as separator:

```
autor;titulo;editora;ano
```

## Project structure

```
Books-API/
  modulo3/
    projeto_livros/
      api/
        main.py
        database.py
        models.py
        routers/
          livros_router.py
      cliente/
        cliente.py
      livros.csv
  requirements.txt
  README.md
```

## What I learned

* How to structure a FastAPI project with routers, models and database session
* How to model data with SQLModel and validate input with Pydantic
* How to build a complete CRUD API with pagination and UUIDs
* How to consume a REST API from a Python CLI client
* How to import data from CSV into a database through an API

## Next steps

* Add automated tests with pytest
* Add Docker support
* Migrate the database to PostgreSQL
* Add authentication with JWT

## Author

**Welbennys Kenedy**
Backend Developer, Python and FastAPI, based in Lisbon, Portugal
[LinkedIn](https://www.linkedin.com/in/welbennys-kenedy) | [Portfolio](https://wekdev.com) | [GitHub](https://github.com/WelbennysKennedy)

## License

MIT
