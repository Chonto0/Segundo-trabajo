"""
ANÁLISIS DE FUNCIÓN DE DENSIDAD DE PROBABILIDAD CONJUNTA
Este script analiza una función de densidad conjunta continua 2D, calculando
sus propiedades estadísticas y generando visualizaciones completas.
"""

# =============================================
# IMPORTACIÓN DE LIBRERÍAS
# =============================================
import numpy as np  # Para operaciones numéricas y arrays
import matplotlib.pyplot as plt  # Para crear gráficas 2D y 3D
import seaborn as sns  # Para estilos y paletas de colores mejoradas
from scipy import integrate  # Para integración numérica
import sympy as sp  # Para matemáticas simbólicas (verificación exacta)

# Configuración inicial
plt.style.use('seaborn-darkgrid')# Estilo de gráficas con grid visible
sns.set_palette("husl")# Paleta de colores arcoíris para las gráficas

print("=== ANÁLISIS DE FUNCIÓN DE DENSIDAD CONJUNTA ===\n")

# =============================================
# 1. VERIFICAR QUE ES UNA DENSIDAD VÁLIDA
# =============================================

def densidad_conjunta(x, y):
    """
    Función de densidad conjunta f_{X,Y}(x,y)
    
    Parámetros:
    x, y: arrays o valores numéricos de las variables aleatorias
    
    Retorna:
    Valor de la densidad en (x,y). Cero fuera de la región de soporte.
    """
    condition = (0 <= y) & (y <= x) & (x <= 1)
    return np.where(condition, 12 * y**2, 0)

# Integrar sobre la región [0,1]x[0,1]
resultado, error = integrate.dblquad(
    lambda y, x: 12 * y**2,  # Función a integrar
    0, 1,  # Límites para x
    lambda x: 0,  # Límite inferior para y
    lambda x: x   # Límite superior para y
)

print("1. VERIFICACIÓN DE DENSIDAD VÁLIDA")
print(f"   ∫∫ f_{{X,Y}}(x,y) dx dy = {resultado:.6f}")
print(f"   Error de integración: {error:.2e}")
# Verificamos si la integral es 1 (con tolerancia numérica)
print(f"   ¿Es una densidad válida? {abs(resultado - 1) < 1e-6}\n")

# =============================================
# 2. CÁLCULO DE DENSIDADES MARGINALES
# =============================================

print("2. DENSIDADES MARGINALES")

# Marginal de X: f_X(x) = ∫ f_{X,Y}(x,y) dy desde 0 hasta x
def marginal_x(x):
    """
    Densidad marginal de X
    Se obtiene integrando la conjunta sobre todos los valores de Y
    """
    return 4 * x**3  # Resultado analítico: ∫₀ˣ 12y² dy = 4x³

# Marginal de Y: f_Y(y) = ∫ f_{X,Y}(x,y) dx desde y hasta 1
def marginal_y(y):
    """
    Densidad marginal de Y  
    Se obtiene integrando la conjunta sobre todos los valores de X
    """
    return 12 * y**2 * (1 - y)  # Resultado analítico: ∫ʸ¹ 12y² dx = 12y²(1-y)

# Verificación numérica de que las marginales integran a 1
int_fx, error_fx = integrate.quad(marginal_x, 0, 1)  # ∫ f_X(x) dx
int_fy, error_fy = integrate.quad(marginal_y, 0, 1)  # ∫ f_Y(y) dy

print(f"   ∫ f_X(x) dx = {int_fx:.6f} (debe ser 1)")
print(f"   ∫ f_Y(y) dy = {int_fy:.6f} (debe ser 1)")

# =============================================
# 3. CÁLCULO DE PROBABILIDAD P(Y < X/2)
# =============================================

def region_probabilidad(x, y):
    """
    Función que define la región Y < X/2 dentro del soporte
    
    Esta función es útil para visualización, no para cálculo directo
    """
    condition = (0 <= y) & (y <= x) & (x <= 1) & (y < x/2)
    return np.where(condition, 12 * y**2, 0)

# Integración sobre la región Y < X/2
# Los límites para y ahora van de 0 a x/2 (en lugar de 0 a x)
prob, error_prob = integrate.dblquad(
    lambda y, x: 12 * y**2,  # Misma función de densidad
    0, 1,  # Límites para x
    lambda x: 0,  # Límite inferior para y
    lambda x: x/2 # Límite superior para y (condición Y < X/2)
)

print(f"\n3. PROBABILIDAD P(Y < X/2)")
print(f"   P(Y < X/2) = {prob:.6f}")
print(f"   En forma fraccionaria: 1/8 = {1/8:.6f}")
print(f"   ¿Coinciden? {abs(prob - 1/8) < 1e-6}\n")

# =============================================
# 4. CÁLCULO DE VALORES ESPERADOS
# =============================================

# E[X] = ∫ x * f_X(x) dx sobre todo el dominio de X
def x_times_fx(x):
    """Función auxiliar para calcular E[X] = ∫ x·f_X(x) dx"""
    return x * marginal_x(x)

def y_times_fy(y):
    """Función auxiliar para calcular E[Y] = ∫ y·f_Y(y) dy"""
    return y * marginal_y(y)

# Cálculo numérico de los valores esperados
E_X, error_EX = integrate.quad(x_times_fx, 0, 1)  # E[X]
E_Y, error_EY = integrate.quad(y_times_fy, 0, 1)  # E[Y]

print("4. VALORES ESPERADOS")
print(f"   E[X] = {E_X:.6f} = 4/5 = {4/5:.6f}")
print(f"   E[Y] = {E_Y:.6f} = 3/5 = {3/5:.6f}")

# =============================================
# SECCIÓN DE VISUALIZACIONES
# =============================================

print("\n5. GENERANDO GRÁFICAS...")

# Crear una malla de puntos para evaluar la función en 2D
x = np.linspace(0, 1, 100)  # 100 puntos entre 0 y 1 para X
y = np.linspace(0, 1, 100)  # 100 puntos entre 0 y 1 para Y
X, Y = np.meshgrid(x, y)    # Crear malla 2D para coordenadas
Z = densidad_conjunta(X, Y) # Evaluar la densidad en toda la malla

# Configurar figura principal con 6 subgráficas (2 filas × 3 columnas)
fig = plt.figure(figsize=(15, 10))

# =============================================
# Gráfica 1: Función de densidad conjunta en 3D
# =============================================
ax1 = fig.add_subplot(2, 3, 1, projection='3d')  # Subplot 3D
# Superficie 3D de la densidad conjunta
surf = ax1.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
ax1.set_xlabel('X')          # Etiqueta eje X
ax1.set_ylabel('Y')          # Etiqueta eje Y  
ax1.set_zlabel('f(X,Y)')     # Etiqueta eje Z (densidad)
ax1.set_title('Función de Densidad Conjunta\nf(X,Y) = 12y²')
plt.colorbar(surf, ax=ax1, shrink=0.5)  # Barra de colores para escala

# =============================================
# Gráfica 2: Región de soporte de la densidad
# =============================================
ax2 = fig.add_subplot(2, 3, 2)  # Subplot 2D normal
# Crear máscara booleana para la región donde la densidad es no cero
soporte = (Y <= X) & (X <= 1) & (Y >= 0)
Z_soporte = np.where(soporte, 1, 0)  # 1 en soporte, 0 fuera
# Gráfica de contorno relleno para mostrar la región
contour = ax2.contourf(X, Y, Z_soporte, levels=1, cmap='Blues', alpha=0.7)
ax2.plot([0, 1], [0, 1], 'r-', linewidth=2, label='y = x')  # Línea y=x
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_title('Región de Soporte: 0 ≤ y ≤ x ≤ 1')
ax2.legend()  # Mostrar leyenda
ax2.grid(True, alpha=0.3)  # Grid semitransparente
ax2.set_aspect('equal')    # Misma escala en ambos ejes

# =============================================
# Gráfica 3: Región de probabilidad Y < X/2
# =============================================
ax3 = fig.add_subplot(2, 3, 3)
# Región de soporte completo (misma que gráfica 2)
soporte_completo = (Y <= X) & (X <= 1) & (Y >= 0)
# Subregión donde Y < X/2 (dentro del soporte)
region_interes = soporte_completo & (Y < X/2)

# Crear matriz para visualización: 
# 0 = fuera de soporte, 1 = soporte, 2 = región Y < X/2
Z_region = np.zeros_like(X)  # Matriz de ceros del mismo tamaño que X
Z_region[soporte_completo] = 1    # Marcar soporte completo
Z_region[region_interes] = 2      # Marcar región de interés

# Gráfica de contorno con dos niveles y colores distintos
contour3 = ax3.contourf(X, Y, Z_region, levels=2, cmap='RdYlBu', alpha=0.7)
ax3.plot([0, 1], [0, 1], 'k-', linewidth=2, label='y = x')      # Línea y=x
ax3.plot([0, 1], [0, 0.5], 'r--', linewidth=2, label='y = x/2') # Línea y=x/2
ax3.set_xlabel('X')
ax3.set_ylabel('Y')
ax3.set_title(f'Región Y < X/2\nP = {prob:.3f} = 1/8')  # Mostrar probabilidad
ax3.legend()
ax3.grid(True, alpha=0.3)
ax3.set_aspect('equal')

# =============================================
# Gráfica 4: Densidad marginal de X
# =============================================
ax4 = fig.add_subplot(2, 3, 4)
x_vals = np.linspace(0, 1, 200)  # Puntos más densos para curva suave
fx_vals = marginal_x(x_vals)     # Evaluar densidad marginal de X
# Curva de la densidad marginal
ax4.plot(x_vals, fx_vals, 'b-', linewidth=2, label='f_X(x) = 4x³')
# Rellenar área bajo la curva
ax4.fill_between(x_vals, fx_vals, alpha=0.3)
ax4.set_xlabel('x')
ax4.set_ylabel('f_X(x)')
ax4.set_title(f'Densidad Marginal de X\nE[X] = {E_X:.3f}')  # Mostrar E[X]
ax4.legend()
ax4.grid(True, alpha=0.3)

# =============================================
# Gráfica 5: Densidad marginal de Y
# =============================================
ax5 = fig.add_subplot(2, 3, 5)
y_vals = np.linspace(0, 1, 200)  # Puntos para eje Y
fy_vals = marginal_y(y_vals)     # Evaluar densidad marginal de Y
ax5.plot(y_vals, fy_vals, 'g-', linewidth=2, label='f_Y(y) = 12y²(1-y)')
ax5.fill_between(y_vals, fy_vals, alpha=0.3)
ax5.set_xlabel('y')
ax5.set_ylabel('f_Y(y)')
ax5.set_title(f'Densidad Marginal de Y\nE[Y] = {E_Y:.3f}')  # Mostrar E[Y]
ax5.legend()
ax5.grid(True, alpha=0.3)

# =============================================
# Gráfica 6: Resumen textual de resultados
# =============================================
ax6 = fig.add_subplot(2, 3, 6)
ax6.axis('off')  # Ocultar ejes para esta subgráfica
# Texto con todos los resultados importantes
resultados_text = (
    f'RESUMEN DE RESULTADOS\n\n'
    f'• ∫∫ f(x,y) dx dy = {resultado:.6f} ✓\n'
    f'• P(Y < X/2) = {prob:.6f} = 1/8\n'
    f'• E[X] = {E_X:.6f} = 4/5\n'
    f'• E[Y] = {E_Y:.6f} = 3/5\n'
    f'• ∫ f_X(x) dx = {int_fx:.6f} ✓\n'
    f'• ∫ f_Y(y) dy = {int_fy:.6f} ✓'
)
# Añadir texto con formato y caja decorativa
ax6.text(0.1, 0.9, resultados_text, transform=ax6.transAxes, 
         fontsize=12, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))

# Ajustar layout para evitar superposiciones
plt.tight_layout()
# Mostrar todas las gráficas
plt.show()

# =============================================
# VERIFICACIÓN SIMBÓLICA (OPCIONAL)
# =============================================
print("\n6. VERIFICACIÓN SIMBÓLICA CON SYMPY")
try:
    # Definir variables simbólicas (números reales positivos)
    x_sym, y_sym = sp.symbols('x y', real=True, positive=True)
    
    # Verificación simbólica de que la integral total es 1
    integral_total = sp.integrate(12*y_sym**2, (y_sym, 0, x_sym), (x_sym, 0, 1))
    print(f"   Verificación simbólica ∫∫ f(x,y) dy dx = {integral_total}")
    
    # Cálculo simbólico de P(Y < X/2)
    prob_sym = sp.integrate(12*y_sym**2, (y_sym, 0, x_sym/2), (x_sym, 0, 1))
    print(f"   P(Y < X/2) = {prob_sym} = {float(prob_sym):.6f}")
    
except Exception as e:
    # En caso de error (por ejemplo, sympy no instalado)
    print(f"   Verificación simbólica no disponible: {e}")

print("\n=== ANÁLISIS COMPLETADO ===")