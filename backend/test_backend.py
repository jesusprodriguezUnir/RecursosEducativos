import os
import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

# Test raíz
def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "mensaje" in response.json()

# Test subida de recurso
@pytest.fixture(scope="function", autouse=True)
def cleanup_files():
    yield
    # Limpia archivos subidos después de cada test
    upload_dir = os.path.join(os.path.dirname(__file__), "..", "uploaded_files")
    if os.path.exists(upload_dir):
        for f in os.listdir(upload_dir):
            os.remove(os.path.join(upload_dir, f))


def test_crud_categoria():
    # Crear categoría
    response = client.post("/categorias", json={"id": 1, "nombre": "Matemáticas", "descripcion": "Área de matemáticas"})
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Matemáticas"
    # Listar categorías
    response = client.get("/categorias")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_crud_subcategoria():
    # Crear subcategoría
    response = client.post("/subcategorias", json={"id": 1, "nombre": "Álgebra", "categoria_id": 1, "descripcion": "Subárea"})
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Álgebra"
    # Listar subcategorías
    response = client.get("/subcategorias")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_crud_usuario():
    # Crear usuario
    response = client.post("/usuarios", json={"id": 1, "nombre": "Juan", "email": "juan@example.com", "password": "1234"})
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "juan@example.com"
    # Listar usuarios
    response = client.get("/usuarios")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_crud_recurso():
    # Crear recurso
    response = client.post("/recursos", json={"id": 1, "titulo": "Libro Álgebra", "descripcion": "Libro PDF", "categoria_id": 1, "subcategoria_id": 1, "archivo_url": "uploaded_files/libro.pdf"})
    assert response.status_code == 200
    data = response.json()
    assert data["titulo"] == "Libro Álgebra"
    # Listar recursos
    response = client.get("/recursos")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_upload_recurso(tmp_path):
    test_file = tmp_path / "test.txt"
    test_file.write_text("contenido de prueba")
    response = client.post(
        "/recursos/upload",
        data={
            "titulo": "Recurso Test",
            "descripcion": "Desc prueba",
            "categoria_id": 1,
            "subcategoria_id": 1
        },
        files={"archivo": ("test.txt", test_file.read_bytes(), "text/plain")}
    )
    assert response.status_code == 200
    data = response.json()
    assert "archivo_url" in data
