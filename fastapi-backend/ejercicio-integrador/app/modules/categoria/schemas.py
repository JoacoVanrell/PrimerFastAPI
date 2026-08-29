from pydantic import BaseModel, Field
from typing import Optional


class CategoriaBase(BaseModel):
    """Campos comunes a todos los esquemas de categoría."""

    # El pattern obliga al formato TRES-LETRAS + guion + DOS-DÍGITOS (INF-01).
    codigo: str = Field(..., pattern=r"^[A-Z]{3}-\d{2}$", examples=["INF-01"])
    descripcion: str = Field(..., min_length=3, examples=["Informática"])
    activo: bool = True


class CategoriaCreate(CategoriaBase):
    # Para crear se exigen todos los campos, sin agregados.
    pass


class CategoriaUpdate(BaseModel):
    # Versión con todo opcional, preparada para un futuro PATCH.
    codigo: Optional[str] = Field(None, pattern=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(None, min_length=3)
    activo: Optional[bool] = None


class CategoriaRead(CategoriaBase):
    # Esquema de salida: agrega el id que genera el sistema.
    id: int
