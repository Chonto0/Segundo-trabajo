# Ejemplo: Distribución de Poisson aplicada a seguros de vida
# -------------------------------------------------------------
# Una compañía de seguros asegura las vidas de 5000 hombres de 42 años.
# La probabilidad de que un hombre muera en un año es 0.001.
# Se desea encontrar la probabilidad de que exactamente 4 mueran en un año.

# --- Importación de librerías ---
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from math import exp, factorial
from scipy.stats import binom, poisson

# --- 1. Parámetros ---
n = 5000        # Número de asegurados
p = 0.001       # Probabilidad de fallecimiento
x = 4           # Número de reclamaciones
mu = n * p      # Valor esperado (λ) para Poisson

# --- 2. Cálculo exacto con distribución binomial ---
# Fórmula: P(X = k) = C(n, k) * p^k * (1 - p)^(n - k)
p_binomial = binom.pmf(x, n, p)

# --- 3. Aproximación con distribución de Poisson ---
# Fórmula: P(X = k) = e^(-λ) * λ^k / k!
p_poisson = exp(-mu) * mu**x / factorial(x)

# --- 4. Comparación con función scipy.stats ---
p_poisson_scipy = poisson.pmf(x, mu)

# --- 5. Mostrar resultados ---
print("=== Resultados ===")
print(f"Parámetros: n={n}, p={p}, λ={mu}")
print(f"P(X=4) Binomial exacta  = {p_binomial:.6f}")
print(f"P(X=4) Poisson manual   = {p_poisson:.6f}")
print(f"P(X=4) Poisson (scipy)  = {p_poisson_scipy:.6f}")
print(f"Diferencia Binomial - Poisson = {abs(p_binomial - p_poisson):.8f}")

# --- 6. Visualización ---
x_vals = np.arange(0, 15)  # Rango razonable de posibles reclamaciones
y_binom = binom.pmf(x_vals, n, p)
y_pois = poisson.pmf(x_vals, mu)

plt.figure(figsize=(8,5))
sns.barplot(x=x_vals, y=y_binom, color='lightgreen', edgecolor='black', label='Binomial exacta')
sns.lineplot(x=x_vals, y=y_pois, color='red', marker='o', label='Aproximación Poisson')

plt.title("Distribución Binomial vs Poisson (Asegurados 42 años)")
plt.xlabel("Número de reclamaciones (X)")
plt.ylabel("P(X = x)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
