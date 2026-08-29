from typing import List, Optional
from .schemas import CategoriaCreate, CategoriaRead

# Persistencia simulada en memoria: una lista y un contador de ids.
# Al reiniciar el servidor se vuelve a este estado inicial.
db_categorias: List[CategoriaRead] = [
    CategoriaRead(id=1, codigo="INF-01", descripcion="Informática", activo=True),
    CategoriaRead(id=2, codigo="LIB-02", descripcion="Librería", activo=True),
]
id_counter = 3


def crear(data: CategoriaCreate) -> CategoriaRead:
    global id_counter
    # data ya viene validada por Pydantic; acá solo se le asigna el id.
    nueva = CategoriaRead(id=id_counter, **data.model_dump())
    db_categorias.append(nueva)
    id_counter += 1
    return nueva


def obtener_todas(skip: int = 0, limit: int = 10) -> List[CategoriaRead]:
    # Paginado por slice sobre la lista.
    return db_categorias[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[CategoriaRead]:
    # Devuelve None si no está: el router decide que eso es un 404.
    for categoria in db_categorias:
        if categoria.id == id:
            return categoria
    return None


def actualizar_total(id: int, data: CategoriaCreate) -> Optional[CategoriaRead]:
    # PUT = reemplazo completo, conservando únicamente el id original.
    for i, categoria in enumerate(db_categorias):
        if categoria.id == id:
            actualizada = CategoriaRead(id=id, **data.model_dump())
            db_categorias[i] = actualizada
            return actualizada
    return None


def desactivar(id: int) -> Optional[CategoriaRead]:
    # Baja lógica: se reemplaza el registro cambiando solo el flag activo.
    for i, categoria in enumerate(db_categorias):
        if categoria.id == id:
            datos = categoria.model_dump()
            datos["activo"] = False
            actualizada = CategoriaRead(**datos)
            db_categorias[i] = actualizada
            return actualizada
    return None
