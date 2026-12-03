import pandas as pd
import joblib
import matplotlib
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

# =====================================
# 1. DATOS DE ENTRENAMIENTO
# =====================================
datos = {
    "clientes": [2, 4, 6, 8, 10],
    "ventas": [100000, 150000, 200000, 250000, 300000]
}
df = pd.DataFrame(datos)
print("DATOS DE ENTRENAMIENTO")
print(df)

# =====================================
# 2. IDENTIFICACION DE VARIABLES
# =====================================
X = df[["clientes"]]   # variable de entrada (independiente)
y = df["ventas"]       # variable de salida (dependiente)

# =====================================
# 3. CREAR Y 4. ENTRENAR EL MODELO
# =====================================
modelo = LinearRegression()
modelo.fit(X, y)
print("\nPendiente (coeficiente):", round(modelo.coef_[0], 2))
print("Intercepto:", round(modelo.intercept_, 2))

# =====================================
# 5. PREDICCION DE PRUEBA
# =====================================
nuevo = pd.DataFrame({"clientes": [12]})
prediccion = modelo.predict(nuevo)[0]
print("\nPrediccion para 12 clientes:", round(prediccion, 2))

# =====================================
# 6. EVALUACION DEL MODELO
# =====================================
y_pred = modelo.predict(X)
print("R2:", round(r2_score(y, y_pred), 4))
print("MAE:", round(mean_absolute_error(y, y_pred), 2))

# =====================================
# 7. GRAFICA (se guarda como grafica.png y se muestra)
# =====================================
plt.scatter(df["clientes"], df["ventas"], label="Datos reales")
plt.plot(df["clientes"], y_pred, color="red", label="Modelo")
plt.xlabel("Clientes")
plt.ylabel("Ventas")
plt.title("Regresion lineal: clientes vs ventas")
plt.legend()
plt.grid(True)
plt.savefig("grafica.png")
if matplotlib.get_backend().lower() != "agg":
    plt.show()   # cierra la ventana para continuar

# =====================================
# 8. GUARDAR EL MODELO ENTRENADO
# =====================================
joblib.dump(modelo, "modelo_ventas.pkl")
print("\nModelo guardado como modelo_ventas.pkl")
