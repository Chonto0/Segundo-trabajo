# Ejemplo de Distribución de Poisson - Accidentes de tránsito
# ------------------------------------------------------------
# En este ejemplo aplicamos la distribución de Poisson para modelar
# el número de accidentes de tránsito que ocurren en una o dos semanas.

# --- Importación de librerías ---
import numpy as np                     # Para manejo de arreglos numéricos
import matplotlib.pyplot as plt        # Para visualización de gráficos
import seaborn as sns                  # Para mejorar la estética de los gráficos
from math import exp, factorial        # Para funciones matemáticas básicas
from scipy.stats import poisson        # Para verificar resultados con funciones estadísticas

# --- 1. Definición de los parámetros del problema ---
mu_semana = 2    # Valor esperado (λ) de accidentes por semana
mu_2semanas = 4  # Valor esperado (λ) de accidentes en 2 semanas (2*2=4)

# --- 2. Cálculo de la probabilidad de que no haya accidentes en una semana ---
# Fórmula de Poisson: P(X = k) = e^(-λ) * λ^k / k!
p0 = exp(-mu_semana) * mu_semana**0 / factorial(0)
print(f"P(X=0) = {p0:.5f}")  # Muestra el resultado con 5 decimales

# --- 3. Probabilidad de tener a lo sumo 3 accidentes en 2 semanas ---
# Se calcula sumando las probabilidades P(X=0), P(X=1), P(X=2) y P(X=3)
P_le3 = sum(exp(-mu_2semanas) * mu_2semanas**x / factorial(x) for x in range(4))
print(f"P(X<=3) = {P_le3:.5f}")

# --- 4. Verificación de resultados utilizando scipy.stats.poisson ---
# pmf = función de masa de probabilidad
# cdf = función de distribución acumulada
p0_check = poisson.pmf(0, mu_semana)       # P(X=0)
P_le3_check = poisson.cdf(3, mu_2semanas)  # P(X<=3)

# Se comparan los resultados obtenidos manualmente con los de scipy
print(f"Verificación (scipy) P(X=0): {p0_check:.5f}")
print(f"Verificación (scipy) P(X<=3): {P_le3_check:.5f}")

# --- 5. Visualización de la distribución ---
# Se crea un rango de valores posibles de X (número de accidentes)
x_vals = np.arange(0, 10)  # De 0 a 9 accidentes
# Se calcula la probabilidad P(X=x) para cada valor
y_vals = poisson.pmf(x_vals, mu_2semanas)

# --- Gráfico ---
plt.figure(figsize=(8,5))  # Tamaño de la figura
sns.barplot(
    x=x_vals,
    y=y_vals,
    color='skyblue',
    edgecolor='black'
)

# Personalización del gráfico
plt.title("Distribución de Poisson (μ = 4)")
plt.xlabel("Número de accidentes en 2 semanas (X)")
plt.ylabel("P(X = x)")
plt.grid(True, linestyle='--', alpha=0.6)  # Cuadrícula tenue

# Muestra el gráfico en pantalla
plt.show()

# --- Interpretación ---
# El gráfico representa la probabilidad de ocurrencia de 0, 1, 2,... accidentes
# durante dos semanas, bajo el supuesto de que los accidentes siguen
# una distribución de Poisson con media μ = 4.
# Observamos que el valor más probable se encuentra alrededor de X=4,
# que coincide con el valor esperado λ.
