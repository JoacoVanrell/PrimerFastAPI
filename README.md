# Ejercicio Integrador — FastAPI

**Alumno:** Joaquín Vanrell
**Universidad:** Universidad de Mendoza
**Materia:** Diseño de Sistemas

API REST con FastAPI sobre dos módulos, **productos** y **categorías**, con
path y query parameters, validación con Pydantic, manejo de errores y baja
lógica. Los datos se guardan en memoria (sin base de datos).

## Estructura

```
fastapi-backend/
├── requirements.txt
├── u_01/                    # Ejercicios sueltos de la Unidad 1
└── ejercicio-integrador/
    ├── app/
    │   ├── main.py          # Fábrica de la app (create_app)
    │   └── modules/
    │       ├── producto/    # schemas.py · services.py · routers.py
    │       └── categoria/   # schemas.py · services.py · routers.py
    └── test/
        └── test_api.http    # 18 casos de prueba
```

## Cómo ejecutarlo

```bash
cd fastapi-backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cd ejercicio-integrador
python -m fastapi dev app/main.py
```

Documentación interactiva en http://127.0.0.1:8000/docs


## Pruebas

Los casos están en `ejercicio-integrador/test/test_api.http`, ejecutables con
la extensión REST Client de VS Code. Cubren los flujos exitosos y los errores
esperados: 404 por recurso inexistente y 422 por validaciones de Pydantic
(patrón del código, precio negativo, `limit` fuera de rango, `id` inválido).
