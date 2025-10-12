"""
ANÁLISIS DE DISTRIBUCIÓN CONJUNTA DISCRETA - 3 MONEDAS
Este script analiza la distribución conjunta de dos variables aleatorias discretas:
X = número de caras en 3 lanzamientos
Y = pago según la aparición de la primera cara

OBJETIVOS:
1. Verificar que la tabla define una distribución válida
2. Calcular distribuciones marginales Px(X) y Py(Y)
3. Calcular probabilidades condicionadas como P(Y=2|X=1)
4. Calcular valores esperados E[X] y E[Y]
"""

# =============================================
# IMPORTACIÓN DE LIBRERÍAS
# =============================================
import numpy as np  # Para operaciones numéricas y manejo de arrays
import matplotlib.pyplot as plt  # Para creación de gráficas 2D
import seaborn as sns  # Para estilos mejorados y visualizaciones estadísticas

# =============================================
# CONFIGURACIÓN INICIAL CORREGIDA
# =============================================
# Mostrar los estilos disponibles para diagnóstico
print("Estilos disponibles en matplotlib:")
print(plt.style.available)

# Configurar el estilo de las gráficas
# 'seaborn-v0_8-darkgrid' proporciona un fondo con grid para mejor legibilidad
plt.style.use('seaborn-v0_8-darkgrid')  # Estilo corregido para versiones recientes

# Configurar paleta de colores para las gráficas
# "husl" proporciona colores distintivos y armónicos
sns.set_palette("husl")

print("=== ANÁLISIS DE DISTRIBUCIÓN CONJUNTA DISCRETA ===\n")

# =============================================
# 1. DEFINICIÓN DE LA TABLA DE PROBABILIDAD CONJUNTA
# =============================================

"""
La tabla representa P(X=x, Y=y) donde:
- X: número de caras en 3 lanzamientos (0, 1, 2, 3)
- Y: pago según regla específica (-1, 1, 2, 3)

Estructura de la tabla:
Filas: valores de Y [-1, 1, 2, 3]
Columnas: valores de X [0, 1, 2, 3]
"""

# Definir la matriz de probabilidad conjunta como array de NumPy
# Cada fila corresponde a un valor de Y, cada columna a un valor de X
prob_conjunta = np.array([
    [1/8, 0,   0,   0],   # Fila Y = -1: solo posible cuando X=0 (ninguna cara)
    [0,   1/8, 2/8, 1/8], # Fila Y = 1: primera cara en lanzamiento 1
    [0,   1/8, 1/8, 0],   # Fila Y = 2: primera cara en lanzamiento 2
    [0,   1/8, 0,   0]    # Fila Y = 3: primera cara en lanzamiento 3
])

# Definir los valores posibles para las variables aleatorias
valores_X = [0, 1, 2, 3]  # Posibles valores de X (número de caras)
valores_Y = [-1, 1, 2, 3] # Posibles valores de Y (pagos)

# Mostrar la tabla de forma legible en consola
print("1. TABLA DE PROBABILIDAD CONJUNTA P(X,Y)")
print("   Y\\X   0     1     2     3")
print("   -----------------------------")
# Iterar sobre cada valor de Y (filas)
for i, y in enumerate(valores_Y):
    print(f"   {y:2}  ", end="")  # Mostrar valor de Y con formato de 2 dígitos
    # Iterar sobre cada valor de X (columnas)
    for j, x in enumerate(valores_X):
        print(f"{prob_conjunta[i,j]:.3f} ", end="")  # Mostrar probabilidad con 3 decimales
    print()  # Nueva línea para siguiente fila

# =============================================
# 2. VERIFICACIÓN DE DISTRIBUCIÓN VÁLIDA
# =============================================

"""
Para que sea una distribución de probabilidad válida:
1. Todas las probabilidades deben ser ≥ 0 ✓ (verificado en la tabla)
2. La suma de todas las probabilidades debe ser exactamente 1
"""

# Calcular la suma total de todas las probabilidades en la tabla
suma_total = np.sum(prob_conjunta)

print(f"\n2. VERIFICACIÓN DE DISTRIBUCIÓN VÁLIDA")
print(f"   Suma total de probabilidades: {suma_total:.6f}")
# Verificar si la suma es 1 (con tolerancia numérica para comparaciones de punto flotante)
print(f"   ¿Es una distribución válida? {abs(suma_total - 1) < 1e-10}")

# =============================================
# 3. CÁLCULO DE DISTRIBUCIONES MARGINALES
# =============================================

"""
Las distribuciones marginales se obtienen sumando sobre la otra variable:
- P_X(x) = Σ_y P(X=x, Y=y) para todo y
- P_Y(y) = Σ_x P(X=x, Y=y) para todo x
"""

print("\n3. DISTRIBUCIONES MARGINALES")

# Marginal de X: sumar sobre las filas (axis=0) - sumar probabilidades para cada columna X
marginal_X = np.sum(prob_conjunta, axis=0)
print("   Marginal de X (P_X(x)):")
# Mostrar cada probabilidad marginal de X
for i, x in enumerate(valores_X):
    print(f"   P(X={x}) = {marginal_X[i]:.3f}")

# Marginal de Y: sumar sobre las columnas (axis=1) - sumar probabilidades para cada fila Y
marginal_Y = np.sum(prob_conjunta, axis=1)
print("\n   Marginal de Y (P_Y(y)):")
# Mostrar cada probabilidad marginal de Y
for i, y in enumerate(valores_Y):
    print(f"   P(Y={y}) = {marginal_Y[i]:.3f}")

# Verificar que las distribuciones marginales también suman 1
print(f"\n   Verificación marginal X: ∑P_X(x) = {np.sum(marginal_X):.6f}")
print(f"   Verificación marginal Y: ∑P_Y(y) = {np.sum(marginal_Y):.6f}")

# =============================================
# 4. PROBABILIDAD CONDICIONAL
# =============================================

"""
Probabilidad condicional: P(A|B) = P(A∩B) / P(B)
En este caso: P(Y=2 | X=1) = P(X=1, Y=2) / P(X=1)
"""

print("\n4. PROBABILIDAD CONDICIONAL")

# Obtener la probabilidad conjunta P(X=1, Y=2)
# Índices: Y=2 está en posición 2, X=1 está en posición 1
prob_conjunta_1_2 = prob_conjunta[2, 1]

# Obtener la probabilidad marginal P(X=1)
prob_marginal_X1 = marginal_X[1]

# Calcular la probabilidad condicional
prob_condicional = prob_conjunta_1_2 / prob_marginal_X1

# Mostrar el cálculo paso a paso
print(f"   P(Y=2 | X=1) = P(X=1,Y=2) / P(X=1)")
print(f"   = {prob_conjunta_1_2:.3f} / {prob_marginal_X1:.3f}")
print(f"   = {prob_condicional:.3f}")

# =============================================
# 5. CÁLCULO DE VALORES ESPERADOS
# =============================================

"""
Valor esperado: E[Z] = Σ z * P(Z=z) para todo z
- E[X] = Σ x * P_X(x)
- E[Y] = Σ y * P_Y(y)
"""

print("\n5. VALORES ESPERADOS")

# Calcular E[X] = 0*P(X=0) + 1*P(X=1) + 2*P(X=2) + 3*P(X=3)
E_X = sum(x * p for x, p in zip(valores_X, marginal_X))

# Mostrar el cálculo detallado de E[X]
print(f"   E[X] = ", end="")
for i, x in enumerate(valores_X):
    print(f"{x}×{marginal_X[i]:.3f}", end="")
    if i < len(valores_X) - 1:
        print(" + ", end="")
print(f" = {E_X:.3f}")

# Calcular E[Y] = (-1)*P(Y=-1) + 1*P(Y=1) + 2*P(Y=2) + 3*P(Y=3)
E_Y = sum(y * p for y, p in zip(valores_Y, marginal_Y))

# Mostrar el cálculo detallado de E[Y]
print(f"   E[Y] = ", end="")
for i, y in enumerate(valores_Y):
    print(f"({y})×{marginal_Y[i]:.3f}", end="")
    if i < len(valores_Y) - 1:
        print(" + ", end="")
print(f" = {E_Y:.3f}")

# =============================================
# 6. VISUALIZACIONES
# =============================================

"""
Crear 6 gráficas para visualizar diferentes aspectos de la distribución:
1. Heatmap de la distribución conjunta
2. Distribución marginal de X
3. Distribución marginal de Y
4. Diagrama de dispersión con burbujas
5. Probabilidades condicionales
6. Resumen de resultados
"""

print("\n6. GENERANDO GRÁFICAS...")

# Configurar figura principal con 2 filas y 3 columnas de subgráficas
fig = plt.figure(figsize=(15, 10))

# =============================================
# Gráfica 1: Heatmap de la distribución conjunta
# =============================================
ax1 = plt.subplot(2, 3, 1)  # Primera subgráfica (fila 1, columna 1)

# Crear heatmap con seaborn para visualización matricial de probabilidades
heatmap = sns.heatmap(
    prob_conjunta,           # Matriz de datos
    annot=True,              # Mostrar valores en cada celda
    fmt='.3f',               # Formato de 3 decimales
    cmap='YlOrRd',           # Mapa de colores: amarillo-naranja-rojo
    cbar_kws={'label': 'Probabilidad'},  # Etiqueta de la barra de colores
    xticklabels=valores_X,   # Etiquetas del eje X
    yticklabels=valores_Y,   # Etiquetas del eje Y
    ax=ax1                   # Ejes donde dibujar
)

# Configurar etiquetas y título
ax1.set_xlabel('X = Número de caras')
ax1.set_ylabel('Y = Pago ($)')
ax1.set_title('Distribución Conjunta P(X,Y)\nHeatmap de Probabilidades')

# =============================================
# Gráfica 2: Distribución marginal de X
# =============================================
ax2 = plt.subplot(2, 3, 2)  # Segunda subgráfica (fila 1, columna 2)

# Crear gráfico de barras para la distribución marginal de X
barras_X = ax2.bar(
    valores_X,           # Valores en el eje X
    marginal_X,          # Alturas de las barras
    color='skyblue',     # Color de relleno
    alpha=0.7,           # Transparencia
    edgecolor='navy'     # Color del borde
)

# Configurar ejes y título
ax2.set_xlabel('X = Número de caras')
ax2.set_ylabel('Probabilidad P(X=x)')
ax2.set_title(f'Distribución Marginal de X\nE[X] = {E_X:.2f}')
ax2.grid(True, alpha=0.3)  # Grid semitransparente

# Añadir etiquetas de valor sobre cada barra
for barra, prob in zip(barras_X, marginal_X):
    height = barra.get_height()  # Altura de la barra
    ax2.text(
        barra.get_x() + barra.get_width()/2.,  # Posición X centrada
        height + 0.01,                         # Posición Y (ligeramente arriba)
        f'{prob:.3f}',                         # Texto con probabilidad
        ha='center', va='bottom'               # Alineación centrada y abajo
    )

# =============================================
# Gráfica 3: Distribución marginal de Y
# =============================================
ax3 = plt.subplot(2, 3, 3)  # Tercera subgráfica (fila 1, columna 3)

# Crear gráfico de barras para la distribución marginal de Y
barras_Y = ax3.bar(
    valores_Y,           # Valores en el eje X
    marginal_Y,          # Alturas de las barras
    color='lightgreen',  # Color de relleno
    alpha=0.7,           # Transparencia
    edgecolor='darkgreen' # Color del borde
)

# Configurar ejes y título
ax3.set_xlabel('Y = Pago ($)')
ax3.set_ylabel('Probabilidad P(Y=y)')
ax3.set_title(f'Distribución Marginal de Y\nE[Y] = {E_Y:.2f}')
ax3.grid(True, alpha=0.3)  # Grid semitransparente

# Añadir etiquetas de valor sobre cada barra
for barra, prob in zip(barras_Y, marginal_Y):
    height = barra.get_height()  # Altura de la barra
    ax3.text(
        barra.get_x() + barra.get_width()/2.,  # Posición X centrada
        height + 0.01,                         # Posición Y (ligeramente arriba)
        f'{prob:.3f}',                         # Texto con probabilidad
        ha='center', va='bottom'               # Alineación centrada y abajo
    )

# =============================================
# Gráfica 4: Diagrama de dispersión con tamaño proporcional a probabilidad
# =============================================
ax4 = plt.subplot(2, 3, 4)  # Cuarta subgráfica (fila 2, columna 1)

# Preparar datos para el diagrama de dispersión
x_scatter = []      # Coordenadas X
y_scatter = []      # Coordenadas Y
sizes = []          # Tamaños de las burbujas
colors_scatter = [] # Colores de las burbujas

# Recorrer todas las combinaciones (X,Y) con probabilidad > 0
for i, y in enumerate(valores_Y):
    for j, x in enumerate(valores_X):
        prob = prob_conjunta[i, j]
        if prob > 0:  # Solo incluir combinaciones con probabilidad positiva
            x_scatter.append(x)
            y_scatter.append(y)
            sizes.append(prob * 2000)  # Escalar tamaño para visualización
            colors_scatter.append(prob)  # Color basado en probabilidad

# Crear diagrama de dispersión con burbujas
scatter = ax4.scatter(
    x_scatter, y_scatter,    # Coordenadas
    s=sizes,                 # Tamaños de las burbujas
    c=colors_scatter,        # Colores basados en probabilidad
    cmap='viridis',          # Mapa de colores
    alpha=0.6,               # Transparencia
    edgecolors='black'       # Bordes negros para mejor contraste
)

# Configurar ejes y título
ax4.set_xlabel('X = Número de caras')
ax4.set_ylabel('Y = Pago ($)')
ax4.set_title('Distribución Conjunta - Diagrama de Burbujas\n(Tamaño ∝ Probabilidad)')
ax4.grid(True, alpha=0.3)

# Añadir barra de colores para interpretar las probabilidades
plt.colorbar(scatter, ax=ax4, label='Probabilidad')

# =============================================
# Gráfica 5: Probabilidades condicionales P(Y|X)
# =============================================
ax5 = plt.subplot(2, 3, 5)  # Quinta subgráfica (fila 2, columna 2)

# Calcular probabilidades condicionales para mostrar
prob_condicionales = []  # Lista de probabilidades
etiquetas = []           # Lista de etiquetas descriptivas

# Calcular P(Y=y|X=x) para todas las combinaciones posibles
for x in valores_X:
    if marginal_X[x] > 0:  # Evitar división por cero
        for y in valores_Y:
            # P(Y=y|X=x) = P(X=x,Y=y) / P(X=x)
            prob_cond = prob_conjunta[valores_Y.index(y), x] / marginal_X[x]
            if prob_cond > 0:  # Solo mostrar probabilidades positivas
                prob_condicionales.append(prob_cond)
                etiquetas.append(f'P(Y={y}|X={x})')

# Crear gráfico de barras para probabilidades condicionales si hay datos
if prob_condicionales:
    barras_cond = ax5.bar(
        range(len(prob_condicionales)),  # Posiciones en el eje X
        prob_condicionales,              # Alturas de las barras
        color='orange',                  # Color de las barras
        alpha=0.7                        # Transparencia
    )
    
    # Configurar ejes y título
    ax5.set_xlabel('Probabilidades Condicionales')
    ax5.set_ylabel('Probabilidad')
    ax5.set_title('Ejemplos de Probabilidades Condicionales P(Y|X)')
    
    # Configurar etiquetas del eje X con rotación para mejor legibilidad
    ax5.set_xticks(range(len(prob_condicionales)))
    ax5.set_xticklabels(etiquetas, rotation=45, ha='right')
    ax5.grid(True, alpha=0.3)
    
    # Añadir valores sobre las barras
    for barra, prob in zip(barras_cond, prob_condicionales):
        height = barra.get_height()
        ax5.text(
            barra.get_x() + barra.get_width()/2.,
            height + 0.01,
            f'{prob:.2f}',
            ha='center', va='bottom', fontsize=9
        )

# =============================================
# Gráfica 6: Resumen de resultados
# =============================================
ax6 = plt.subplot(2, 3, 6)  # Sexta subgráfica (fila 2, columna 3)
ax6.axis('off')  # Ocultar ejes para esta subgráfica

# Texto con resumen completo de todos los resultados
resumen_texto = (
    f'RESUMEN DE RESULTADOS\n\n'
    f'VERIFICACIONES:\n'
    f'• ∑P(X,Y) = {suma_total:.6f} ✓\n'
    f'• ∑P_X(x) = {np.sum(marginal_X):.6f} ✓\n'
    f'• ∑P_Y(y) = {np.sum(marginal_Y):.6f} ✓\n\n'
    f'PROBABILIDAD CONDICIONAL:\n'
    f'• P(Y=2|X=1) = {prob_condicional:.3f}\n\n'
    f'VALORES ESPERADOS:\n'
    f'• E[X] = {E_X:.3f}\n'
    f'• E[Y] = {E_Y:.3f}\n\n'
    f'INTERPRETACIÓN:\n'
    f'• En promedio: {E_X:.1f} caras\n'
    f'• Pago esperado: ${E_Y:.2f}'
)

# Mostrar el texto del resumen con formato atractivo
ax6.text(
    0.05, 0.95,                    # Posición (5% desde izquierda, 95% desde abajo)
    resumen_texto,                 # Texto a mostrar
    transform=ax6.transAxes,       # Usar coordenadas relativas al eje
    fontsize=11,                   # Tamaño de fuente
    verticalalignment='top',       # Alineación vertical
    bbox=dict(
        boxstyle='round',          # Estilo de caja redondeada
        facecolor='lightblue',     # Color de fondo
        alpha=0.8                  # Transparencia
    ),
    fontfamily='monospace'         # Fuente monoespaciada para alineación
)

# =============================================
# AJUSTAR LAYOUT Y MOSTRAR GRÁFICAS
# =============================================
plt.tight_layout()  # Ajustar automáticamente el espaciado entre subgráficas
plt.show()          # Mostrar todas las gráficas

# =============================================
# ANÁLISIS ADICIONAL EN CONSOLA
# =============================================
print("\n7. ANÁLISIS ADICIONAL")

# Verificar si las variables X e Y son independientes
print("   ¿Son X e Y independientes?")
son_independientes = True

# Dos variables son independientes si P(X,Y) = P(X)P(Y) para todo x,y
for i, y in enumerate(valores_Y):
    for j, x in enumerate(valores_X):
        # Calcular diferencia entre P(X,Y) y P(X)P(Y)
        diferencia = abs(prob_conjunta[i,j] - marginal_X[j] * marginal_Y[i])
        if diferencia > 1e-10:  # Si hay diferencia significativa
            son_independientes = False
            break
    if not son_independientes:
        break

print(f"   {not son_independientes} (no son independientes)")

# Mostrar todas las combinaciones con probabilidad positiva
print(f"\n   Combinaciones con probabilidad > 0:")
for i, y in enumerate(valores_Y):
    for j, x in enumerate(valores_X):
        if prob_conjunta[i,j] > 0:
            print(f"   • X={x}, Y={y}: P = {prob_conjunta[i,j]:.3f}")

print("\n=== ANÁLISIS COMPLETADO ===")