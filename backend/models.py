from pydantic import BaseModel

class Categoria(BaseModel):
    id: int
    nombre: str
    descripcion: str | None = None

class Subcategoria(BaseModel):
    id: int
    nombre: str
    categoria_id: int
    descripcion: str | None = None

class Recurso(BaseModel):
    id: int
    titulo: str
    descripcion: str | None = None
    categoria_id: int
    subcategoria_id: int | None = None
    archivo_url: str | None = None

class Usuario(BaseModel):
    id: int
    nombre: str
    email: str
    password: str
