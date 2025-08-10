from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes import router
from .routes_recursos import router as recursos_router
app = FastAPI()

# Configuración de CORS para permitir peticiones desde el frontend Angular
origins = [
    "http://localhost:4200",  # Cambia si tu frontend está en otra URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(recursos_router)

@app.get("/")
def read_root():
    return {"mensaje": "API de Recursos Educativos funcionando"}
