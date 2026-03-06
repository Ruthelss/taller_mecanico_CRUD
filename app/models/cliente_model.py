from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Cliente(Base):
    __tablename__ = "cliente"

    
    idcliente = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    telefono = Column(Integer)
    email = Column(String(50))

    
    vehiculos = relationship("Vehiculo", back_populates="dueño")