from sqlalchemy.orm import Session
from app.schemas.taller_schema import RegistroClienteVehiculo
from app.repositories import cliente_repository, vehiculo_repository

def registrar_cliente_y_vehiculo(db: Session, datos: RegistroClienteVehiculo):
    
    cliente_guardado = cliente_repository.crear_cliente(db=db, cliente_data=datos.cliente)
    
    
    vehiculo_guardado = vehiculo_repository.crear_vehiculo(
        db=db, 
        vehiculo_data=datos.vehiculo, 
        id_del_dueño=cliente_guardado.idcliente # Este es el ID que generó MySQL
    )
    
    #Devolvemos un resumen de lo que pasó
    return {
        "mensaje": "Cliente y vehículo registrados con éxito",
        "cliente_id": cliente_guardado.idcliente,
        "vehiculo_id": vehiculo_guardado.idvehi
    }