# API Predicción de Ventas (Regresión lineal + FastAPI)

Modelo de regresión lineal que estima las ventas según el número de clientes
(`ventas = 25.000 × clientes + 50.000`), guardado en `modelo_ventas.pkl` y servido con FastAPI.

## Ejecutar en local
```
python -m venv venv
venv\Scripts\activate          # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python entrenar.py             # genera modelo_ventas.pkl
uvicorn main:app --reload      # abre http://127.0.0.1:8000/docs
```

## Predicción
`POST /predecir` con el cuerpo:
```json
{ "clientes": 12 }
```
Respuesta:
```json
{ "clientes": 12, "ventas_estimadas": 350000.0 }
```

## Despliegue en Render
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

Enlace de la API: _(pegar aquí el enlace de Render)_
