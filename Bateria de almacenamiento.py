# Ejemplo: Distribución Normal - Duración de baterías
# ----------------------------------------------------
# Duración promedio = 3.0 años
# Desviación estándar = 0.5 años
# Calcular P(X < 2.3)

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm

# --- 1. Parámetros ---
mu = 3.0       # media
sigma = 0.5    # desviación estándar
x_val = 2.3    # valor de interés

# --- 2. Calcular valor Z ---
z = (x_val - mu) / sigma
print(f"Valor Z: {z:.2f}")

# --- 3. Calcular probabilidad acumulada ---
P = norm.cdf(x_val, loc=mu, scale=sigma)
print(f"P(X < {x_val}) = {P:.4f}")

# --- 4. Crear rango de valores X ---
x = np.linspace(mu - 4*sigma, mu + 4*sigma, 200)
y = norm.pdf(x, mu, sigma)

# --- 5. Gráfico con sombreado del área ---
plt.figure(figsize=(8,5))
sns.lineplot(x=x, y=y, color='blue', label='Distribución normal')

# sombrear el área P(X < 2.3)
x_fill = np.linspace(mu - 4*sigma, x_val, 100)
y_fill = norm.pdf(x_fill, mu, sigma)
plt.fill_between(x_fill, y_fill, color='skyblue', alpha=0.5, label=f"P(X<{x_val})={P:.4f}")

# marcar media y valor
plt.axvline(mu, color='red', linestyle='--', label='Media (μ=3.0)')
plt.axvline(x_val, color='black', linestyle=':', label=f'X={x_val}')

# etiquetas
plt.title("Distribución Normal de Duración de Baterías")
plt.xlabel("Duración (años)")
plt.ylabel("Densidad de probabilidad")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
