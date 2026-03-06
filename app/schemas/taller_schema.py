from pydantic import BaseModel

class ClienteCreate(BaseModel):
    nombre: str
    telefono: str 


class VehiculoCreate(BaseModel):
    placa: str    
    modelo: str

class RegistroClienteVehiculo(BaseModel):
    cliente: ClienteCreate
    vehiculo: VehiculoCreate