# archivo: densidad_continua_chocolates.py
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from fractions import Fraction
from scipy import integrate
import os
from matplotlib.patches import Polygon

# -------------------------
# Definición de la densidad
# -------------------------
def f_xy(x, y):
    """Densidad f(x,y) = (2/5)(2x + 3y) en [0,1]x[0,1], 0 fuera."""
    if 0.0 <= x <= 1.0 and 0.0 <= y <= 1.0:
        return (2.0/5.0) * (2.0*x + 3.0*y)
    else:
        return 0.0

# -------------------------
# Verificación analítica (impresa)
# -------------------------
print("VERIFICACIÓN ANALÍTICA")
print("----------------------")
print("1) No negatividad: (2/5)(2x+3y) >= 0 en [0,1]x[0,1] -> OK\n")

print("2) Integral total:")
print("   ∫_{y=0}^{1} ∫_{x=0}^{1} (2/5)(2x+3y) dx dy")
print("   interior: ∫_0^1 (2x+3y) dx = [x^2 + 3yx]_0^1 = 1 + 3y")
print("   luego: (2/5) ∫_0^1 (1 + 3y) dy = (2/5)[ y + (3/2) y^2 ]_0^1 = (2/5)*(1 + 3/2) = 1")
print("   => integral total = 1  (por tanto es densidad conjunta)\n")

# -------------------------
# Cálculo exacto P(R)
# -------------------------
# Región R: 1/4 < y < 1/2, 0 < x < y/2
# Analíticamente ya vimos que:
num = Fraction(49, 1920)
num_dec = float(num)
print("CÁLCULO ANALÍTICO DE P(R):")
print("  R = { (x,y) | 1/4 < y < 1/2 ; 0 < x < y/2 }")
print("  Resultado exacto: P(R) = 49/1920")
print(f"  Resultado decimal: {num_dec:.10f}\n")

# -------------------------
# Comprobación numérica con scipy.integrate.dblquad
# -------------------------
print("COMPROBACIÓN NUMÉRICA (dblquad):")
# Integrand for dblquad expects integrand(x, y) with x inner, y outer typically:
integrand = lambda x, y: (2.0/5.0)*(2.0*x + 3.0*y)
# bounds: x from 0 to y/2, y from 1/4 to 1/2
y_low, y_high = 1/4.0, 1/2.0
x_lower = lambda y: 0.0
x_upper = lambda y: 0.5 * y

val_num, err = integrate.dblquad(integrand, y_low, y_high, x_lower, x_upper)
print(f"  Integral numérica = {val_num:.12f}; estimación error = {err:.2e}")
print(f"  Diferencia con exacto = {val_num - num_dec:.12e}\n")

# -------------------------
# Gráfica: heatmap y región R
# -------------------------
print("Generando heatmap de f(x,y) y resaltando R...")

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(7,6))

# Grid para mostrar densidad
n = 200
x = np.linspace(0, 1, n)
y = np.linspace(0, 1, n)
X, Y = np.meshgrid(x, y)
Z = (2.0/5.0)*(2.0*X + 3.0*Y)    # densidad evaluada en la malla (válida en [0,1]^2)

# Mostrar como imshow (origin='lower' para que y crezca hacia arriba)
im = ax.imshow(Z, origin='lower', extent=[0,1,0,1], aspect='auto')
cbar = plt.colorbar(im, ax=ax)
cbar.set_label('f(x,y)')

# Contorno opcional
cs = ax.contour(X, Y, Z, levels=8, linewidths=0.6, alpha=0.8)

# Resaltar la región R: polígono (x from 0 to y/2) for y in [1/4, 1/2]
# Construct polygon coordinates for plotting the trapezoid curve:
ys = np.linspace(1/4.0, 1/2.0, 50)
poly_coords = []
# along lower x=0 up y from 1/4 to 1/2
for yy in ys:
    poly_coords.append((0.0, yy))
# then along x = y/2 back down (from y=1/2 to 1/4)
for yy in ys[::-1]:
    poly_coords.append((0.5*yy, yy))

poly = Polygon(poly_coords, closed=True, facecolor='none', edgecolor='red', linewidth=2, linestyle='--', label='Región R')
ax.add_patch(poly)

# Etiquetas y título
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Heatmap de la densidad f(x,y) = (2/5)(2x+3y) en [0,1]^2\nRegión R resaltada (borde rojo)')

# Añadir leyenda y mostrar
ax.legend(loc='upper left')
plt.tight_layout()

# Guardar figuras en carpeta output_plots
out_dir = "output_plots_continuo"
import os
os.makedirs(out_dir, exist_ok=True)
heatmap_path = os.path.join(out_dir, "heatmap_densidad.png")
plt.savefig(heatmap_path, dpi=300)
print(f"  Heatmap guardado en: {heatmap_path}")

plt.show()

# -------------------------
# Imprimir resumen final
# -------------------------
print("\nRESUMEN FINAL:")
print(f"  - Verificación: integral total = 1  -> f(x,y) es densidad.")
print(f"  - P(R) exacta = {num}  ; decimal ≈ {num_dec:.10f}")
print("  - Comprobación numérica con dblquad mostrada arriba (debe coincidir muy bien).")
print("\nEJECUCIÓN COMPLETA.")
