from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib

# =====================================
# 1. CREAR LA API
# =====================================
app = FastAPI(
    title="API Prediccion de Ventas",
    description="API que utiliza un modelo de regresion lineal (clientes -> ventas)",
    version="1.0"
)

# =====================================
# 2. CARGAR EL MODELO ENTRENADO
# (ruta relativa a este archivo, para que funcione igual en Render)
# =====================================
RUTA_MODELO = Path(__file__).parent / "modelo_ventas.pkl"
modelo = joblib.load(RUTA_MODELO)
print("Modelo entrenado cargado correctamente")

# =====================================
# 3. DEFINIR LOS DATOS DE ENTRADA
# =====================================
class DatosEntrada(BaseModel):
    clientes: int = Field(..., ge=0, examples=[12])

# =====================================
# 4. RUTA PRINCIPAL
# =====================================
@app.get("/")
def inicio():
    return {"mensaje": "API de prediccion funcionando", "documentacion": "/docs"}

# =====================================
# 5. RUTA DE PREDICCION
# =====================================
@app.post("/predecir")
def predecir(datos: DatosEntrada):
    entrada = pd.DataFrame({"clientes": [datos.clientes]})
    prediccion = modelo.predict(entrada)[0]
    return {
        "clientes": datos.clientes,
        "ventas_estimadas": round(float(prediccion), 2)
    }
