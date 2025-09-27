from fastapi import FastAPI
from app.routes import producto

app = FastAPI(title="Sistema de Gestión de Productos de Panadería")

app.include_router(producto.router)
