from fastapi import APIRouter
from .models import Categoria, Subcategoria, Recurso, Usuario

router = APIRouter()

# Rutas de ejemplo para categorías
@router.get("/categorias")
def listar_categorias():
    return []

@router.post("/categorias")
def crear_categoria(categoria: Categoria):
    return categoria

# Rutas de ejemplo para subcategorías
@router.get("/subcategorias")
def listar_subcategorias():
    return []

@router.post("/subcategorias")
def crear_subcategoria(subcategoria: Subcategoria):
    return subcategoria

# Rutas de ejemplo para recursos
@router.get("/recursos")
def listar_recursos():
    return []

@router.post("/recursos")
def crear_recurso(recurso: Recurso):
    return recurso

# Rutas de ejemplo para usuarios
@router.get("/usuarios")
def listar_usuarios():
    return []

@router.post("/usuarios")
def crear_usuario(usuario: Usuario):
    return usuario
