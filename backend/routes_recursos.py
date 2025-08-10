import os
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from .models_orm import CategoriaORM, SubcategoriaORM, RecursoORM, UsuarioORM
from .database import Base, engine
from .dependencies import get_db

router = APIRouter()

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/recursos/upload")
def upload_recurso(
    titulo: str = Form(...),
    descripcion: str = Form(None),
    categoria_id: int = Form(...),
    subcategoria_id: int = Form(None),
    archivo: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_location = os.path.join(UPLOAD_DIR, archivo.filename)
    with open(file_location, "wb") as f:
        f.write(archivo.file.read())
    recurso = RecursoORM(
        titulo=titulo,
        descripcion=descripcion,
        categoria_id=categoria_id,
        subcategoria_id=subcategoria_id,
        archivo_url=file_location
    )
    db.add(recurso)
    db.commit()
    db.refresh(recurso)
    return {"id": recurso.id, "archivo_url": recurso.archivo_url}
