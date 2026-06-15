from contextlib import asynccontextmanager
from fastapi import FastAPI

from .database import criar_db_tabelas
from .routers import livros_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_db_tabelas()
    yield

app = FastAPI(title="API de Livros", lifespan=lifespan)
app.include_router(livros_router.router)