from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import products  # Importamos el módulo de rutas

app = FastAPI(
    title="Mi ejemplo de API",
    description="Ejemplo de FastAPI",
    version="1.0.0"
)

# --- Configuración de CORS ---
origins = [
    "http://localhost:3000",
    "https://miapp.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Incluir rutas ---
app.include_router(products.router)
