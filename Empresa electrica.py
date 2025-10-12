# Ejemplo: Distribución Normal - Duración de bombillas
# ----------------------------------------------------
# Duración ~ N(μ=800, σ=40)
# Calcular P(778 < X < 834)

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm

# --- 1. Parámetros ---
mu = 800        # media
sigma = 40      # desviación estándar
x1, x2 = 778, 834  # valores del intervalo

# --- 2. Cálculo de valores Z ---
z1 = (x1 - mu) / sigma
z2 = (x2 - mu) / sigma
print(f"Z1 = {z1:.2f}, Z2 = {z2:.2f}")

# --- 3. Probabilidades acumuladas ---
P_z1 = norm.cdf(x1, loc=mu, scale=sigma)
P_z2 = norm.cdf(x2, loc=mu, scale=sigma)

# --- 4. Probabilidad entre ambos valores ---
P_intervalo = P_z2 - P_z1
print(f"P(778 < X < 834) = {P_intervalo:.4f}")

# --- 5. Gráfico de la distribución ---
x = np.linspace(mu - 4*sigma, mu + 4*sigma, 300)
y = norm.pdf(x, mu, sigma)

plt.figure(figsize=(9,5))
sns.lineplot(x=x, y=y, color='blue', label='Distribución Normal')

# sombrear el área entre 778 y 834
x_fill = np.linspace(x1, x2, 100)
y_fill = norm.pdf(x_fill, mu, sigma)
plt.fill_between(x_fill, y_fill, color='skyblue', alpha=0.5, label=f"P(778<X<834)={P_intervalo:.4f}")

# marcar líneas de referencia
plt.axvline(mu, color='red', linestyle='--', label='Media (μ=800)')
plt.axvline(x1, color='black', linestyle=':', label='X1=778')
plt.axvline(x2, color='black', linestyle=':', label='X2=834')

# etiquetas y detalles
plt.title("Distribución Normal - Duración de bombillas")
plt.xlabel("Duración (horas)")
plt.ylabel("Densidad de probabilidad")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
