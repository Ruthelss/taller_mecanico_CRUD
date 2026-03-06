from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class OrdenServicio(Base):
    __tablename__ = "orden_servicio"

    
    id_orden = Column(Integer, primary_key=True, index=True)
    vehiculo_id = Column(Integer, ForeignKey("vehiculo.idvehi"))
    descripcion = Column(String(50))
    costo = Column(Numeric(10, 2))

    
    vehiculo = relationship("Vehiculo", back_populates="ordenes")