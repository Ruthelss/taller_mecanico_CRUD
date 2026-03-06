from fastapi import FastAPI
from app.routers import taller_router

app = FastAPI(title="Taller Mecánico API")

app.include_router(taller_router.router)

#endpoint de prueba (Read Root)
@app.get("/")
def read_root():
    return "Endpoint de bienvenida para verificar que la API está arriba."