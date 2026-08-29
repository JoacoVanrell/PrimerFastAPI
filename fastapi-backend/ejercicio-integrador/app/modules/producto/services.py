from typing import List, Optional
from .schemas import ProductoCreate, ProductoRead

# Persistencia simulada en memoria. Se guardan objetos ProductoRead porque
# ya tienen el id asignado. Al reiniciar el servidor la lista arranca vacía.
db_productos: List[ProductoRead] = []
id_counter = 1


def crear(data: ProductoCreate) -> ProductoRead:
    global id_counter
    # data llega validada por Pydantic; el service solo asigna el id.
    nuevo = ProductoRead(id=id_counter, **data.model_dump())
    db_productos.append(nuevo)
    id_counter += 1
    return nuevo


def obtener_todos(skip: int, limit: int) -> List[ProductoRead]:
    # Paginado por slice sobre la lista.
    return db_productos[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ProductoRead]:
    # Devuelve None si no está: el router traduce eso a un 404.
    for producto in db_productos:
        if producto.id == id:
            return producto
    return None


def actualizar_total(id: int, data: ProductoCreate) -> Optional[ProductoRead]:
    # PUT = reemplazo completo, conservando únicamente el id original.
    for i, producto in enumerate(db_productos):
        if producto.id == id:
            actualizado = ProductoRead(id=id, **data.model_dump())
            db_productos[i] = actualizado
            return actualizado
    return None


def desactivar(id: int) -> Optional[ProductoRead]:
    # Baja lógica: se reemplaza el registro cambiando solo el flag activo.
    for i, producto in enumerate(db_productos):
        if producto.id == id:
            datos = producto.model_dump()
            datos["activo"] = False
            actualizado = ProductoRead(**datos)
            db_productos[i] = actualizado
            return actualizado
    return None


def obtener_estado_stock(id: int) -> Optional[dict]:
    producto = obtener_por_id(id)
    if not producto:
        return None

    # Regla de negocio: vive en el service, no en el router.
    alerta_stock = producto.stock < producto.stock_minimo

    return {
        "stock": producto.stock,
        "bajo_stock_minimo": alerta_stock,
        "activo": producto.activo,
    }
