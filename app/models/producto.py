from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, func
from app.database import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False)
    sku = Column(String(50), unique=True, nullable=False, index=True)
    categoria = Column(String(20), nullable=False)
    precio_unitario = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)
    disponible = Column(Boolean, default=True)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now())
    fecha_actualizacion = Column(DateTime(timezone=True), onupdate=func.now())
