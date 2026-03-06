from sqlalchemy.orm import Session
from app.models.cliente_model import Cliente
from app.schemas.taller_schema import ClienteCreate

def crear_cliente(db: Session, cliente_data: ClienteCreate):
    nuevo_cliente = Cliente(
        nombre=cliente_data.nombre,
        telefono=cliente_data.telefono,
        email="Sin email" #
    )
    
    
    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente) 
    
    return nuevo_cliente 