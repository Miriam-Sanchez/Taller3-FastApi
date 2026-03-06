from fastapi import FastAPI
from presentacion.cliente_router import router

app = FastAPI()

@app.get("/", summary="Read Root")
def read_root():
    return "Bienvenido al Taller"

app.include_router(router, prefix="/api/v1/taller")
