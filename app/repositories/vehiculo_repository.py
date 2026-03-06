from sqlalchemy.orm import Session
from app.models.vehiculo_model import Vehiculo
from app.schemas.taller_schema import VehiculoCreate

def crear_vehiculo(db: Session, vehiculo_data: VehiculoCreate, id_del_dueño: int):

    nuevo_vehiculo = Vehiculo(
        cliente_id=id_del_dueño,      
        marca=vehiculo_data.placa,     
        modelo=vehiculo_data.modelo
    )
    
    db.add(nuevo_vehiculo)
    db.commit()
    db.refresh(nuevo_vehiculo)
    
    return nuevo_vehiculo
