from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.taller_schema import RegistroClienteVehiculo
from app.services import taller_service

# url base para todas las rutas de taller
router = APIRouter(prefix="/api/v1/taller", tags=["Taller Mecánico"])

#función nos abre una conexión a la base de datos por cada petición
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Aquí definimos la ruta final (el POST)
@router.post("/registrar-cliente-vehiculo")
def registrar_cliente_vehiculo(datos: RegistroClienteVehiculo, db: Session = Depends(get_db)):
    
    return taller_service.registrar_cliente_y_vehiculo(db=db, datos=datos)
