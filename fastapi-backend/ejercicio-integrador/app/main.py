from fastapi import FastAPI
from app.modules.producto.routers import router as producto_router
from app.modules.categoria.routers import router as categoria_router


def create_app() -> FastAPI:
    """
    Fábrica de la aplicación.

    Arma la app y le engancha un router por módulo, de manera que cada
    entidad quede aislada en su propia carpeta.
    """
    app = FastAPI(
        title="API Integradora - Unidad 1",
        description=(
            "Ejercicio integrador: path y query parameters, body con Pydantic, "
            "manejo de errores y baja lógica sobre productos y categorías."
        ),
        version="1.0.0",
    )

    app.include_router(producto_router)
    app.include_router(categoria_router)

    return app


app = create_app()
