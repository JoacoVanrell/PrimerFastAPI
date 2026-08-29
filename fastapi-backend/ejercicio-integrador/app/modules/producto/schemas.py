from pydantic import BaseModel, Field
from typing import Optional


class ProductoBase(BaseModel):
    """Campos comunes a todos los esquemas de producto."""

    nombre: str = Field(..., examples=["Teclado Mecánico"])
    categoria: str = Field(..., pattern=r"^[A-Z]{3}-\d{2}$", examples=["INF-01"])
    precio: float = Field(gt=0, examples=[89.90])
    stock: int = Field(ge=0, examples=[30])
    stock_minimo: int = Field(ge=0, examples=[8])
    activo: bool = True


class ProductoCreate(ProductoBase):
    # Hereda todo y no agrega nada: para crear hay que mandar los campos completos.
    pass


class ProductoUpdate(BaseModel):
    # Todos los campos opcionales. Queda listo por si más adelante se suma un
    # PATCH (actualización parcial); el PUT actual no lo usa.
    nombre: Optional[str] = None
    categoria: Optional[str] = Field(None, pattern=r"^[A-Z]{3}-\d{2}$")
    precio: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    stock_minimo: Optional[int] = Field(None, ge=0)
    activo: Optional[bool] = None


class ProductoRead(ProductoBase):
    # Esquema de salida: lo que se guarda y se devuelve siempre lleva id.
    id: int


class ProductoStockResponse(BaseModel):
    # Respuesta acotada del endpoint /stock: no expone el producto entero.
    stock: int
    bajo_stock_minimo: bool
    activo: bool
