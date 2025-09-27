from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class ProductoBase(BaseModel):
    nombre: str = Field(..., max_length=150)
    sku: str = Field(..., max_length=50)
    categoria: str
    precio_unitario: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    disponible: Optional[bool] = True

    @validator('categoria')
    def categoria_valida(cls, v):
        categorias = ["Pan", "Pasteleria", "Bebidas", "Otros"]
        if v not in categorias:
            raise ValueError(f"Categoría inválida. Debe ser una de: {', '.join(categorias)}")
        return v

class ProductoCreate(ProductoBase):
    pass

from typing import Optional

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=150)
    categoria: Optional[str] = None
    precio_unitario: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    disponible: Optional[bool] = None

    @validator('categoria')
    def categoria_valida(cls, v):
        if v is None:
            return v
        categorias = ["Pan", "Pasteleria", "Bebidas", "Otros"]
        if v not in categorias:
            raise ValueError(f"Categoría inválida. Debe ser una de: {', '.join(categorias)}")
        return v

class ProductoOut(ProductoBase):
    id: int
    fecha_registro: datetime
    fecha_actualizacion: Optional[datetime]

    class Config:
        from_attributes = True
