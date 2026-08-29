from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List
from . import schemas, services

router = APIRouter(prefix="/productos", tags=["Productos"])


# El router no resuelve nada por su cuenta: valida la entrada con Pydantic,
# delega en services y traduce el "None" del service a un error HTTP.
@router.post(
    "/", response_model=schemas.ProductoRead, status_code=status.HTTP_201_CREATED
)
def alta_producto(producto: schemas.ProductoCreate):
    """Da de alta un producto. Devuelve 201 y el registro ya con su id."""
    return services.crear(producto)


@router.get(
    "/", response_model=List[schemas.ProductoRead], status_code=status.HTTP_200_OK
)
def listar_productos(skip: int = Query(0, ge=0), limit: int = Query(10, le=50)):
    """Listado paginado. skip y limit viajan como query parameters."""
    return services.obtener_todos(skip, limit)


@router.get(
    "/{id}", response_model=schemas.ProductoRead, status_code=status.HTTP_200_OK
)
def detalle_producto(id: int = Path(..., gt=0)):
    """Busca un producto por id (path parameter). Si no existe, 404."""
    producto = services.obtener_por_id(id)
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return producto


@router.put(
    "/{id}", response_model=schemas.ProductoRead, status_code=status.HTTP_200_OK
)
def actualizar_producto(producto: schemas.ProductoCreate, id: int = Path(..., gt=0)):
    """
    Reemplazo total del producto.

    Pide ProductoCreate y no ProductoUpdate porque un PUT exige el recurso
    completo: los campos que no mandes no se conservan, se pisan.
    """
    actualizado = services.actualizar_total(id, producto)
    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return actualizado


@router.put(
    "/{id}/desactivar",
    response_model=schemas.ProductoRead,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(id: int = Path(..., gt=0)):
    """
    Baja lógica: el producto no se borra de la lista, queda con activo=False
    para no perder el historial.
    """
    desactivado = services.desactivar(id)
    if not desactivado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return desactivado


@router.get(
    "/{id}/stock",
    response_model=schemas.ProductoStockResponse,
    status_code=status.HTTP_200_OK,
)
def consultar_stock(id: int = Path(..., gt=0)):
    """
    Estado de stock del producto.

    El cálculo de la alerta vive en el service; acá solo se devuelve el
    resultado con un response_model distinto al del resto de los endpoints.
    """
    resultado = services.obtener_estado_stock(id)
    if not resultado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return resultado
