## Documentación interactiva

FastAPI genera automáticamente documentación OpenAPI accesible en:

- [http://localhost:8000/docs](http://localhost:8000/docs) (Swagger UI)
- [http://localhost:8000/redoc](http://localhost:8000/redoc) (ReDoc)

## Ejemplos de peticiones

### Crear una categoría

```http
POST /categorias
Content-Type: application/json

{
	"id": 1,
	"nombre": "Matemáticas",
	"descripcion": "Área de matemáticas"
}
```

### Subir un recurso

```http
POST /recursos/upload
Content-Type: multipart/form-data

titulo: "Libro Álgebra"
descripcion: "Libro PDF"
categoria_id: 1
subcategoria_id: 1
archivo: [archivo.pdf]
```

### Listar recursos

```http
GET /recursos
```

Puedes probar todos los endpoints y sus parámetros directamente desde la documentación interactiva.

# Backend FastAPI para Gestión de Recursos Educativos

Este proyecto es el backend para una aplicación Angular que gestiona recursos educativos, permitiendo organizar materiales por categorías, subcategorías y usuarios, con subida de archivos y persistencia en SQLite.

## Requisitos

- Python 3.12+
- FastAPI
- Uvicorn
- SQLAlchemy
- pytest (para pruebas)

## Instalación

1. Clona el repositorio o copia los archivos en tu máquina.
2. Instala las dependencias en el entorno virtual:
	```powershell
	D:/Proyectos/Python/RecursosEducativos/.venv/Scripts/python.exe -m pip install -r backend/requirements.txt
	```

## Estructura del proyecto

- `main.py`: Punto de entrada de la API.
- `models.py`: Modelos Pydantic para validación.
- `models_orm.py`: Modelos ORM para SQLAlchemy y SQLite.
- `database.py`: Configuración de la base de datos.
- `dependencies.py`: Dependencias para inyección de sesión DB.
- `routes.py`: Endpoints CRUD básicos.
- `routes_recursos.py`: Endpoint para subida de archivos y persistencia.
- `uploaded_files/`: Carpeta donde se guardan los archivos subidos.
- `test_backend.py`: Pruebas unitarias de todos los endpoints.

## Uso

Para iniciar el servidor ejecuta:

```powershell
D:/Proyectos/Python/RecursosEducativos/.venv/Scripts/python.exe -m uvicorn backend.main:app --reload
```

La API estará disponible en [http://localhost:8000](http://localhost:8000)

## Endpoints principales

- `/categorias` (GET, POST): Listar y crear categorías
- `/subcategorias` (GET, POST): Listar y crear subcategorías
- `/recursos` (GET, POST): Listar y crear recursos
- `/usuarios` (GET, POST): Listar y crear usuarios
- `/recursos/upload` (POST): Subir archivos y registrar recursos

## Pruebas unitarias

Para ejecutar las pruebas:

```powershell
D:/Proyectos/Python/RecursosEducativos/.venv/Scripts/python.exe -m pytest backend/test_backend.py
```

Las pruebas cubren todos los endpoints principales y la subida de archivos.

## Notas

- Los archivos subidos se almacenan en la carpeta `uploaded_files`.
- La base de datos SQLite se crea en el archivo `recursos.db`.
- El backend está preparado para integrarse con el frontend Angular ubicado en `D:/Programas/angular/recursoseducativos-spa`.
