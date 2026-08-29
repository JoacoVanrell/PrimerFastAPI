from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List
from . import schemas, services

router = APIRouter(prefix="/categorias", tags=["Categorías"])


@router.post(
    "/", response_model=schemas.CategoriaRead, status_code=status.HTTP_201_CREATED
)
def alta_categoria(categoria: schemas.CategoriaCreate):
    """Crea una categoría. El código debe respetar el patrón AAA-99."""
    return services.crear(categoria)


@router.get(
    "/", response_model=List[schemas.CategoriaRead], status_code=status.HTTP_200_OK
)
def listar_categorias(skip: int = Query(0, ge=0), limit: int = Query(10, le=50)):
    """Listado paginado por query parameters (limit tope 50)."""
    return services.obtener_todas(skip, limit)


@router.get(
    "/{id}", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK
)
def detalle_categoria(id: int = Path(..., gt=0)):
    """Busca una categoría por id. Si el service devuelve None, responde 404."""
    categoria = services.obtener_por_id(id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return categoria


@router.put(
    "/{id}", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK
)
def actualizar_categoria(categoria: schemas.CategoriaCreate, id: int = Path(..., gt=0)):
    """Reemplazo total: hay que enviar todos los campos, no solo los que cambian."""
    actualizada = services.actualizar_total(id, categoria)
    if not actualizada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return actualizada


@router.put(
    "/{id}/desactivar",
    response_model=schemas.CategoriaRead,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(id: int = Path(..., gt=0)):
    """Baja lógica: deja la categoría en activo=False en vez de eliminarla."""
    desactivada = services.desactivar(id)
    if not desactivada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return desactivada
