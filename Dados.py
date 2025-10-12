import itertools
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------------
# 1. Espacio muestral de dos dados
# -------------------------------
dados = list(itertools.product(range(1, 7), repeat=2))
suma_dados = [sum(par) for par in dados]

# -------------------------------
# 2. Función de probabilidad (PMF)
# -------------------------------
valores, cuentas = np.unique(suma_dados, return_counts=True)
probabilidades = cuentas / len(suma_dados)

# Crear DataFrame
df = pd.DataFrame({
    "Suma": valores,
    "Frecuencia": cuentas,
    "Probabilidad": probabilidades
})

# -------------------------------
# 3. Función acumulativa (CDF)
# -------------------------------
df["Acumulada"] = df["Probabilidad"].cumsum()

# -------------------------------
# 4. Valor medio y varianza
# -------------------------------
valor_medio = np.sum(df["Suma"] * df["Probabilidad"])
varianza = np.sum(((df["Suma"] - valor_medio) ** 2) * df["Probabilidad"])

print("TABLA DE DISTRIBUCIÓN")
print(df)
print("\nValor Medio (Esperanza):", valor_medio)
print("Varianza:", varianza)

# -------------------------------
# 5. Gráficas
# -------------------------------

# Gráfico PMF
plt.figure(figsize=(8, 5))
sns.barplot(x=df["Suma"], y=df["Probabilidad"], palette="Blues_d")
plt.title("Función de Probabilidad (PMF) - Suma de dos dados")
plt.xlabel("Suma")
plt.ylabel("Probabilidad")
plt.show()

# Gráfico CDF
plt.figure(figsize=(8, 5))
sns.lineplot(x=df["Suma"], y=df["Acumulada"], marker="o")
plt.title("Función Acumulativa (CDF) - Suma de dos dados")
plt.xlabel("Suma")
plt.ylabel("Probabilidad acumulada")
plt.ylim(0, 1.05)
plt.show()
