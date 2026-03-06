from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculo"

    
    idvehi = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("cliente.idcliente"))
    marca = Column(String(50))
    modelo = Column(String(50))

    # Relaciones
    dueño = relationship("Cliente", back_populates="vehiculos")
   