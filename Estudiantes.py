import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from math import comb
from fractions import Fraction
import os

# -----------------------------
# Configuración
# -----------------------------
total = 8
muestra = 2
den = comb(total, muestra)  # denominador común = 28
out_dir = "output_plots"
os.makedirs(out_dir, exist_ok=True)

# -----------------------------
# Cálculo con procedimiento
# -----------------------------
print("PROCEDIMIENTO PARA HALLAR f(x,y)\n")
print(f"Total de estudiantes = {total} (3 sistemas, 2 electrónica, 3 industrial)")
print(f"Se seleccionan {muestra} estudiantes sin orden. Denominador = C({total},{muestra}) = {den}\n")

valores = []
print("Cálculos por cada par (x,y):")
for x in range(3):  # x = 0,1,2 (sistemas)
    for y in range(3):  # y = 0,1,2 (electrónica)
        restante = 2 - x - y  # número de industriales en la muestra
        if 0 <= restante <= 3:
            c1 = comb(3, x)
            c2 = comb(2, y)
            c3 = comb(3, restante)
            num = c1 * c2 * c3
            prob = Fraction(num, den)
            valores.append((x, y, prob))
            # Mostrar el procedimiento en terminal
            print(f" (x={x}, y={y}) -> industriales = {restante}")
            print(f"   combinaciones: C(3,{x}) * C(2,{y}) * C(3,{restante}) = {c1} * {c2} * {c3} = {num}")
            print(f"   P(X={x},Y={y}) = {num}/{den} = {prob} ≈ {float(prob):.6f}\n")

# -----------------------------
# Crear DataFrame con fracciones
# -----------------------------
df = pd.DataFrame(valores, columns=["X (Sistemas)", "Y (Electrónica)", "P(X,Y)"])

# Tabla pivotada en fracciones
tabla_frac = df.pivot(index="X (Sistemas)", columns="Y (Electrónica)", values="P(X,Y)")

# Añadir sumas marginales y total (igual que en tu código original)
tabla_frac.loc["Total"] = tabla_frac.sum()
tabla_frac["Total"] = tabla_frac.sum(axis=1)

print("\nTabla de probabilidades conjuntas (fracciones con sumatorias):")
print(tabla_frac)

# -----------------------------
# Heatmap con anotaciones en fracciones
# -----------------------------
tabla_num = tabla_frac.copy().astype(object)
for i in tabla_num.index:
    for j in tabla_num.columns:
        if tabla_num.loc[i, j] != 0 and tabla_num.loc[i, j] is not np.nan:
            tabla_num.loc[i, j] = float(tabla_num.loc[i, j])
        else:
            tabla_num.loc[i, j] = 0.0

plt.figure(figsize=(7,5))
sns.heatmap(tabla_num.astype(float), annot=tabla_frac, fmt="", cmap="Blues", cbar=True, linewidths=0.5, linecolor="gray")
plt.title("Función de probabilidad conjunta f(x,y) con sumatorias (fracciones)")
heatmap_path = os.path.join(out_dir, "heatmap_fxy.png")
plt.savefig(heatmap_path, dpi=300)
plt.show()
print(f"\nHeatmap guardado en: {heatmap_path}")

# -----------------------------
# Scatter con resaltado de región R
# -----------------------------
plt.figure(figsize=(6,6))
plt.scatter(df["X (Sistemas)"], df["Y (Electrónica)"], 
            s=200, c=[float(p) for p in df["P(X,Y)"]], 
            cmap="viridis", edgecolors="black")

# Resaltar puntos de la región R (x+y <= 1)
R = df[(df["X (Sistemas)"] + df["Y (Electrónica)"]) <= 1]
plt.scatter(R["X (Sistemas)"], R["Y (Electrónica)"],
            s=350, facecolors="none", edgecolors="red", linewidths=2, label="Región R (x+y ≤ 1)")

# Etiquetas en fracción
for i, row in df.iterrows():
    plt.text(row["X (Sistemas)"]+0.05, row["Y (Electrónica)"]+0.05, 
             str(row["P(X,Y)"]), fontsize=9)

plt.xlabel("X = Nº de Sistemas")
plt.ylabel("Y = Nº de Electrónica")
plt.title("Casos posibles (X,Y) en el plano cartesiano (fracciones)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
scatter_path = os.path.join(out_dir, "scatter_xy.png")
plt.savefig(scatter_path, dpi=300)
plt.colorbar(label="Probabilidad (decimal)")
plt.show()
print(f"Scatter guardado en: {scatter_path}")

# -----------------------------
# Parte (b)
# -----------------------------
prob_R = sum(R["P(X,Y)"])
print("\nCÁLCULO PARTE (b):")
print("Región R = {(x,y) | x + y ≤ 1}")
print("Pares en R:", list(zip(R["X (Sistemas)"], R["Y (Electrónica)"])))
print(f"P((X,Y) ∈ R) = {prob_R}  (fracción) = {float(prob_R):.6f} (decimal)")
