from math import comb, factorial, sqrt, erf
import itertools
import random
import itertools
import random

# ============================================================
# Ejercicio 1: Selección aleatoria de 3 estudiantes de un salón
# ------------------------------------------------------------
# Datos del problema:
# 8 estudiantes de Electrónica (E)
# 3 estudiantes de Sistemas (S)
# 9 estudiantes de Industrial (I)
# Total = 20 estudiantes
#
# Se seleccionan 3 estudiantes al azar.
# Se pide calcular las probabilidades de los siguientes eventos:
#
# a) Los 3 estudiantes sean de Electrónica
# b) Los 3 estudiantes sean de Sistemas
# c) 2 de Electrónica y 1 de Sistemas
# d) Al menos 1 sea de Sistemas
# e) Se escoja 1 de cada carrera
# f) Se seleccionen en el orden: Electrónico - Sistemas - Industrial
#
# Se resolverá de dos maneras:
#   1. Sin reemplazo (análisis combinatorio)
#   2. Con reemplazo (eventos independientes)
#
# ============================================================
# ----------------------------
# Datos del problema
# ----------------------------
n_E = 8   # Electrónica
n_S = 3   # Sistemas
n_I = 9   # Industrial
N = n_E + n_S + n_I  # Total de estudiantes

# Función auxiliar para mostrar porcentajes
def formatear(p):
    return f"{p:.6f} ({p*100:.2f}%)"


# ============================================================
# 1. SIN REEMPLAZO (ANÁLISIS COMBINATORIO)
# ============================================================
total_combinaciones = comb(N, 3)  # Total de formas de elegir 3 sin orden

# a) Los 3 de Electrónica
p_a_no = comb(n_E, 3) / total_combinaciones

# b) Los 3 de Sistemas
p_b_no = comb(n_S, 3) / total_combinaciones

# c) 2 de Electrónica y 1 de Sistemas
p_c_no = (comb(n_E, 2) * comb(n_S, 1)) / total_combinaciones

# d) Al menos 1 de Sistemas = 1 - P(ninguno de Sistemas)
p_d_no = 1 - (comb(N - n_S, 3) / total_combinaciones)

# e) 1 de cada carrera (E, S, I)
p_e_no = (comb(n_E, 1) * comb(n_S, 1) * comb(n_I, 1)) / total_combinaciones

# f) Orden específico E - S - I
p_f_no = (n_E / N) * (n_S / (N - 1)) * (n_I / (N - 2))


# ============================================================
# 2. CON REEMPLAZO (EVENTOS INDEPENDIENTES)
# ============================================================
pE = n_E / N
pS = n_S / N
pI = n_I / N

# a) Los 3 de Electrónica
p_a_si = pE ** 3

# b) Los 3 de Sistemas
p_b_si = pS ** 3

# c) 2 de Electrónica y 1 de Sistemas (en cualquier orden)
p_c_si = comb(3, 2) * (pE ** 2) * pS

# d) Al menos 1 de Sistemas
p_d_si = 1 - (1 - pS) ** 3

# e) 1 de cada carrera (en cualquier orden)
p_e_si = factorial(3) * pE * pS * pI  # 3! * pE * pS * pI

# f) Orden específico E - S - I
p_f_si = pE * pS * pI


# ============================================================
# RESULTADOS EN PANTALLA
# ============================================================
print("============================================================")
print("PROBABILIDADES SIN REEMPLAZO Y CON REEMPLAZO")
print("============================================================")
print(f"Total de estudiantes: {N} (E={n_E}, S={n_S}, I={n_I})\n")

print("---- SIN REEMPLAZO ----")
print(f"a) 3 Electrónica            : {formatear(p_a_no)}")
print(f"b) 3 Sistemas               : {formatear(p_b_no)}")
print(f"c) 2 Electrónica y 1 Sistemas: {formatear(p_c_no)}")
print(f"d) Al menos 1 Sistemas      : {formatear(p_d_no)}")
print(f"e) 1 de cada carrera        : {formatear(p_e_no)}")
print(f"f) Orden E-S-I              : {formatear(p_f_no)}")

print("\n---- CON REEMPLAZO ----")
print(f"a) 3 Electrónica            : {formatear(p_a_si)}")
print(f"b) 3 Sistemas               : {formatear(p_b_si)}")
print(f"c) 2 Electrónica y 1 Sistemas: {formatear(p_c_si)}")
print(f"d) Al menos 1 Sistemas      : {formatear(p_d_si)}")
print(f"e) 1 de cada carrera        : {formatear(p_e_si)}")
print(f"f) Orden E-S-I              : {formatear(p_f_si)}")

# ============================================================
# Ejercicio 2: Ordenamiento de libros 
# ============================================================
# Datos:
# - 4 libros diferentes de Ingeniería (I1, I2, I3, I4)
# - 6 libros diferentes de Inglés    (G1..G6)  (G de "Gramática/inglés")
# - 2 libros diferentes de Física    (F1, F2)
#
# Preguntas:
# a) ¿De cuántas formas es posible ordenarlos si los libros de cada asignatura deben estar todos juntos?
# b) ¿De cuántas formas si solamente los libros de Ingeniería deben estar juntos?
# ============================================================



# ----------------------------
# Datos del problema
# ----------------------------
ingenieria = ['I1', 'I2', 'I3', 'I4']   # 4 libros de Ingeniería
ingles     = ['G1', 'G2', 'G3', 'G4', 'G5', 'G6']  # 6 libros de Inglés
fisica     = ['F1', 'F2']               # 2 libros de Física

# conteos
n_I = len(ingenieria)   # 4
n_G = len(ingles)       # 6
n_F = len(fisica)       # 2
N_total = n_I + n_G + n_F  # 12

# ----------------------------
# Utilidades
# ----------------------------
def pretty_int(x: int) -> str:
    """Formato legible para enteros grandes."""
    return f"{x:,}"

def sample_from_iterable(it, n):
    """Toma los primeros n elementos de un iterable (sin forzar a lista entera)."""
    res = []
    for i, x in enumerate(it):
        if i >= n:
            break
        res.append(x)
    return res

# ============================================================
# PARTE A: Todos los libros de cada asignatura deben estar juntos
# ============================================================
# Razonamiento:
# - Si cada materia va como un bloque (Engineering, English, Physics),
#   tenemos 3 bloques que podemos permutar entre sí: 3! formas.
# - Dentro de cada bloque, los libros son distinguibles y se pueden
#   ordenar internamente: 4! formas para Ingeniería, 6! para Inglés y 2! para Física.
# - Por tanto el total es: 3! * 4! * 6! * 2!

formas_a = factorial(3) * factorial(n_I) * factorial(n_G) * factorial(n_F)

# ============================================================
# PARTE B: Solo los libros de Ingeniería deben estar juntos
# ============================================================
# Razonamiento:
# - Tratamos el bloque de Ingeniería como un "super-libro" + los otros 8 libros
#   (6 de Inglés + 2 de Física) = en total 9 "elementos" (1 bloque + 8 libros individuales).
# - Esos 9 elementos se pueden ordenar en 9! formas.
# - Además, dentro del bloque de Ingeniería, los 4 libros se pueden ordenar en 4! formas.
# - Por tanto el total es: 9! * 4!

formas_b = factorial(9) * factorial(n_I)

# ============================================================
# Mostrar resultados numéricos y explicación
# ============================================================
print("================================================================")
print("ORDENAMIENTO DE LIBROS - Resultados y explicación")
print("================================================================")
print(f"Libros totales = {N_total} (Ingeniería={n_I}, Inglés={n_G}, Física={n_F})\n")

print("A) Todos los libros de cada asignatura deben estar juntos:")
print("   Fórmula: 3! * 4! * 6! * 2!")
print(f"   Cálculo: 3! = {factorial(3)}, 4! = {factorial(n_I)}, 6! = {factorial(n_G)}, 2! = {factorial(n_F)}")
print(f"   Total de ordenamientos (A): {pretty_int(formas_a)}\n")

print("B) Solo los libros de Ingeniería deben estar juntos:")
print("   Tratamiento: bloque(Ing) + 8 libros individuales => 9 elementos en total")
print("   Fórmula: 9! * 4!")
print(f"   Cálculo: 9! = {factorial(9)}, 4! = {factorial(n_I)}")
print(f"   Total de ordenamientos (B): {pretty_int(formas_b)}\n")

# ============================================================
# Ejercicio 3 COMITÉ: Ingenieros y Abogados 
# ============================================================
# Datos:
# - 5 Ingenieros: E1, E2, E3, E4, E5
# - 7 Abogados : A1, A2, A3, A4, A5, A6, A7
#
# Se forma un comité de: 2 Ingenieros y 3 Abogados.
#
# Preguntas:
# a) Cualquier Ingeniero y cualquier Abogado (conteo total).
# b) Un abogado determinado (por ejemplo A1) debe pertenecer al comité.
# c) Algunos ingenieros determinados NO pueden pertenecer al comité.
# ============================================================



# ----------------------------
# Datos básicos
# ----------------------------
ingenieros = ['E1','E2','E3','E4','E5']     # 5 ingenieros
abogados    = ['A1','A2','A3','A4','A5','A6','A7']  # 7 abogados

# Requerimiento del comité
k_ing = 2  # número de ingenieros a elegir
k_abo = 3  # número de abogados a elegir

def pretty_int(x):
    return f"{x:,}"

# ------------------------------------------------------------
# A) Cualquier Ingeniero y cualquier Abogado
# ------------------------------------------------------------
# Razonamiento:
# - Elegir 2 ingenieros entre 5: C(5,2)
# - Elegir 3 abogados entre 7: C(7,3)
# - Combinaciones independientes => producto: C(5,2) * C(7,3)
comb_ing_total = comb(len(ingenieros), k_ing)   # C(5,2)
comb_abo_total = comb(len(abogados), k_abo)      # C(7,3)
total_a = comb_ing_total * comb_abo_total

# ------------------------------------------------------------
# B) Un abogado determinado debe pertenecer (ejemplo: 'A1')
# ------------------------------------------------------------
# Razonamiento:
# - Fijamos A1 en el comité (ya está elegido 1 de los 3 abogados).
# - Quedan por elegir 2 abogados de los 6 restantes: C(6,2).
# - Ingenieros siguen siendo: C(5,2).
# - Total: C(5,2) * C(6,2)
abogado_fijo = 'A1'
comb_abo_con_fijo = comb(len(abogados)-1, k_abo-1)  # C(6,2)
total_b = comb_ing_total * comb_abo_con_fijo

# ------------------------------------------------------------
# C) Ingenieros determinados NO pueden pertenecer (caso general)
# ------------------------------------------------------------
# Aquí implementamos una función flexible: le pasas una lista de ingenieros prohibidos
# y te devuelve cuántas formas posibles hay.
def contar_con_ingenieros_prohibidos(prohibidos):
    """
    prohibidos: lista de nombres de ingenieros (por ejemplo ['E2','E5'])
    Retorna: número de comités válidos (combinatorio) y enumeración (verificación)
    """
    # calcular cuantos ingenieros quedan elegibles
    eligibles = [e for e in ingenieros if e not in prohibidos]
    n_eligibles = len(eligibles)
    # si hay menos de k_ing ingenieros elegibles, no es posible formar el comité
    if n_eligibles < k_ing:
        comb_ing = 0
    else:
        comb_ing = comb(n_eligibles, k_ing)
    # abogados no cambian en este enunciado
    comb_abo = comb(len(abogados), k_abo)
    total = comb_ing * comb_abo
    return {
        'prohibidos': list(prohibidos),
        'n_eligibles': n_eligibles,
        'comb_ing': comb_ing,
        'comb_abo': comb_abo,
        'total': total,
        'eligibles_list': eligibles
    }

# Ejemplos: 1 ingeniero prohibido, 2 prohibidos, 3 prohibidos
ejemplo1 = contar_con_ingenieros_prohibidos(['E1'])        # 1 prohibido
ejemplo2 = contar_con_ingenieros_prohibidos(['E1','E2'])  # 2 prohibidos
ejemplo3 = contar_con_ingenieros_prohibidos(['E1','E2','E3'])  # 3 prohibidos

# ------------------------------------------------------------
# VERIFICACIÓN POR ENUMERACIÓN para asegurar que
# los conteos combinatorios son correctos.
# ------------------------------------------------------------
def verificar_enumeracion(prohibidos=set(), abogado_fijo=None):
    """
    prohibidos: set de ingenieros que NO PUEDEN pertenecer.
    abogado_fijo: nombre de abogado que debe pertenecer (o None).
    Retorna el conteo obtenido por enumeración y ejemplos (muestras).
    """
    cont = 0
    ejemplos = []
    # generar todas las combinaciones posibles de ingenieros y abogados
    for combo_ing in itertools.combinations(ingenieros, k_ing):
        # verificar si contiene algún prohibido
        if any(e in prohibidos for e in combo_ing):
            continue
        for combo_abo in itertools.combinations(abogados, k_abo):
            if abogado_fijo is not None and abogado_fijo not in combo_abo:
                continue
            cont += 1
            if len(ejemplos) < 6:  # guardar unas pocas muestras
                ejemplos.append((combo_ing, combo_abo))
    return cont, ejemplos

# Verificaciones:
# A) sin restricciones
ver_a_count, ver_a_ej = verificar_enumeracion()

# B) abogado fijo = 'A1'
ver_b_count, ver_b_ej = verificar_enumeracion(abogado_fijo=abogado_fijo)

# C) ejemplos de prohibidos
ver_c1_count, ver_c1_ej = verificar_enumeracion(prohibidos=set(['E1']))
ver_c2_count, ver_c2_ej = verificar_enumeracion(prohibidos=set(['E1','E2']))
ver_c3_count, ver_c3_ej = verificar_enumeracion(prohibidos=set(['E1','E2','E3']))

# ------------------------------------------------------------
# IMPRESIÓN DE RESULTADOS Y EXPLICACIONES
# ------------------------------------------------------------
print("============================================================")
print("EJERCICIO 3 — FORMACIÓN DE COMITÉ (2 Ingenieros, 3 Abogados)")
print("============================================================\n")

print("DATOS: 5 Ingenieros (E1..E5), 7 Abogados (A1..A7)")
print(f"Requisito comité: {k_ing} ingenieros y {k_abo} abogados\n")

# A)
print("A) Cualquier Ingeniero y cualquier Abogado")
print("   Cálculo combinatorio:")
print(f"     C(5,2) = {comb(len(ingenieros), k_ing)}  (maneras de elegir 2 ingenieros)")
print(f"     C(7,3) = {comb(len(abogados), k_abo)}  (maneras de elegir 3 abogados)")
print(f"     Total = C(5,2)*C(7,3) = {comb_ing_total} * {comb_abo_total} = {pretty_int(total_a)}")
print("   Verificación por enumeración (brute-force):", ver_a_count)
print("   Ejemplos (algunos comités):")
for ing, abo in ver_a_ej:
    print(f"     Ingenieros: {ing}  |  Abogados: {abo}")
print()

# B)
print("B) Un abogado determinado debe pertenecer (ejemplo: A1)")
print("   Razonamiento:")
print("     - Fijamos A1, por tanto elegimos 2 abogados de los 6 restantes: C(6,2)")
print(f"     C(6,2) = {comb(len(abogados)-1, k_abo-1)}")
print(f"     Total = C(5,2) * C(6,2) = {comb_ing_total} * {comb_abo_con_fijo} = {pretty_int(total_b)}")
print("   Verificación por enumeración (brute-force):", ver_b_count)
print("   Ejemplos (algunos comités con A1):")
for ing, abo in ver_b_ej:
    print(f"     Ingenieros: {ing}  |  Abogados: {abo}")
print()

# C)
print("C) Ingenieros determinados NO pueden pertenecer (caso general)")
print("   Explicación: si se prohíben r ingenieros, quedan (5 - r) elegibles.")
print("   Si quedan menos de 2 elegibles no se puede formar el comité.\n")

for label, ejemplo in [('1 prohibido (E1)', ejemplo1),
                       ('2 prohibidos (E1,E2)', ejemplo2),
                       ('3 prohibidos (E1,E2,E3)', ejemplo3)]:
    print(f"   {label}:")
    print(f"     Ingenieros elegibles: {ejemplo['n_eligibles']} -> C(n_eligibles,2) = {ejemplo['comb_ing']}")
    print(f"     Abogados: C(7,3) = {ejemplo['comb_abo']}")
    print(f"     Total = {pretty_int(ejemplo['total'])}")
    # mostrar verificación correspondiente
    if ejemplo['prohibidos'] == ['E1']:
        print(f"     Verificación (enumeración): {ver_c1_count}")
    elif ejemplo['prohibidos'] == ['E1','E2']:
        print(f"     Verificación (enumeración): {ver_c2_count}")
    elif ejemplo['prohibidos'] == ['E1','E2','E3']:
        print(f"     Verificación (enumeración): {ver_c3_count}")
    print()

# ============================================================
# Ejercicio 4 del proyecto ORDENAMIENTO DE ESTUDIANTES
# ============================================================
# Enunciado:
# Se ordenan en fila 5 estudiantes de Electrónica, 2 estudiantes de Sistemas
# y 3 estudiantes de Industrial. ¿De cuántas formas es posible ordenarlos,
# si los estudiantes de la misma carrera NO se distinguen entre sí?
#
# Idea principal (combinatoria):
# Si tenemos N objetos con repeticiones, el número de ordenamientos distintos
# (permutaciones de un multiconjunto) es:
#    N! / (n1! * n2! * ... * nk!)
# Donde n1, n2, ... son las multiplicidades de los elementos iguales.
#
# Aquí:
#  - Electrónica: 5 (indistinguibles entre sí)
#  - Sistemas   : 2
#  - Industrial : 3
#  - Total N = 5 + 2 + 3 = 10
#
# Fórmula: 10! / (5! * 2! * 3!) = 2520 (resultado)
#
# ============================================================



# ----------------------------
# Datos
# ----------------------------
n_E = 5  # Electrónica (E)
n_S = 2  # Sistemas    (S)
n_I = 3  # Industrial  (I)
N = n_E + n_S + n_I  # Total = 10

# Etiquetas (para presentar resultados)
labels = {
    'E': 'Electrónica',
    'S': 'Sistemas',
    'I': 'Industrial'
}

# ----------------------------
# 1) Cálculo combinatorio (cerrado)
# ----------------------------
numerador = factorial(N)
denominador = factorial(n_E) * factorial(n_S) * factorial(n_I)
resultado_formula = numerador // denominador

print("============================================================")
print("EJERCICIO 4 — ORDENAMIENTO DE ESTUDIANTES (INDISTINGUIBLES)")
print("============================================================\n")
print(f"Datos: E={n_E}, S={n_S}, I={n_I}  -> Total N = {N}\n")
print("Fórmula (permutaciones de un multiconjunto):")
print(f"  N! / (n_E! * n_S! * n_I!)")
print(f"  {N}! / ({n_E}! * {n_S}! * {n_I}!)")
print(f"  {numerador:,} / ({factorial(n_E):,} * {factorial(n_S):,} * {factorial(n_I):,})")
print(f"  = {numerador:,} / {denominador:,}")
print(f"Resultado (número de ordenamientos distintos): {resultado_formula:,}\n")


# ============================================================
# Ejercicio 5 Probabilidades con dados
# ============================================================
# Enunciado:
# a) No obtener un total de 7 u 11 en ninguno de los 2 lanzamientos de un par de dados no alterados.
# b) Obtener tres veces el número 6, en 5 lanzamientos de un dado no alterado.
# ============================================================



# ----------------------------
# Parámetros y funciones
# ----------------------------
def fmt(p):
    """Formato decimal y porcentaje."""
    return f"{p:.9f} ({p*100:.6f}%)"

def simulate_two_pair_dice(trials=100_000):
    """
    Simula: hacer 2 lanzamientos de un par de dados (cada lanzamiento = suma de 2 dados).
    Retorna la fracción de veces que NO aparece 7 ni 11 en ninguno de los dos lanzamientos.
    """
    count_no_7_or_11 = 0
    for _ in range(trials):
        ok = True
        for _ in range(2):  # dos lanzamientos de par de dados
            d1 = random.randint(1,6)
            d2 = random.randint(1,6)
            s = d1 + d2
            if s == 7 or s == 11:
                ok = False
                break
        if ok:
            count_no_7_or_11 += 1
    return count_no_7_or_11 / trials

def simulate_binomial_sixes(n=5, k=3, trials=100_000):
    """
    Simula n lanzamientos de un dado y cuenta la fracción de ensayos con exactamente k seises.
    """
    count_k = 0
    for _ in range(trials):
        sixes = 0
        for _ in range(n):
            if random.randint(1,6) == 6:
                sixes += 1
        if sixes == k:
            count_k += 1
    return count_k / trials

# ============================================================
# PARTE A: No obtener 7 ni 11 en ninguno de los 2 lanzamientos
# ============================================================
# Paso a paso (análisis):
# - Un "lanzamiento de un par de dados" produce una suma con 36 equiprobables resultados (6x6).
# - Contar cuántas combinaciones dan 7 y cuántas dan 11:
#    Suma = 7 -> combinaciones: (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) => 6/36 = 1/6
#    Suma = 11 -> combinaciones: (5,6),(6,5) => 2/36 = 1/18
# - Probabilidad de obtener 7 o 11 en un lanzamiento: P(7 or 11) = 6/36 + 2/36 = 8/36 = 2/9
# - Probabilidad de NO obtener (7 ni 11) en un lanzamiento = 1 - 2/9 = 7/9
# - Son dos lanzamientos independientes (cada lanzamiento vuelve a tener 36 resultados equiprobables),
#   por lo que la probabilidad de que en ninguno de los dos salga 7 ni 11 es:
#      (7/9) * (7/9) = (7/9)^2 = 49/81

p7 = 6/36.0
p11 = 2/36.0
p_7_or_11 = p7 + p11          # 8/36 = 2/9
p_not_7_or_11_single = 1 - p_7_or_11  # 7/9
p_not_7_or_11_two = p_not_7_or_11_single ** 2  # (7/9)^2

# ============================================================
# PARTE B: Obtener exactamente 3 veces el número 6 en 5 lanzamientos
# ============================================================
# Paso a paso (análisis):
# - Cada lanzamiento de un dado no alterado tiene P(6) = 1/6, P(not 6) = 5/6.
# - Número de ensayos n = 5, queremos k = 3 éxitos (seis).
# - Distribución binomial: P(X = k) = C(n,k) * p^k * (1-p)^(n-k)
#   Aquí: P = C(5,3) * (1/6)^3 * (5/6)^2

n = 5
k = 3
p_six = 1/6.0
p_not_six = 1 - p_six
p_exact_3_sixes = comb(n, k) * (p_six ** k) * (p_not_six ** (n - k))

# ============================================================
# Mostrar resultados analíticos
# ============================================================
print("============================================================")
print("EJERCICIO 5 — Dados")
print("============================================================\n")

print("PARTE A) No obtener un total de 7 u 11 en ninguno de los 2 lanzamientos de un par de dados")
print("  P(7)     = 6/36 = ", f"{p7:.9f}")
print("  P(11)    = 2/36 = ", f"{p11:.9f}")
print("  P(7 or 11) = P(7)+P(11) = ", f"{p_7_or_11:.9f} (== 2/9)")
print("  P(no 7 ni 11 en un lanzamiento) = 1 - 2/9 = ", f"{p_not_7_or_11_single:.9f} (== 7/9)")
print("  P(no 7 ni 11 en los 2 lanzamientos) = (7/9)^2 = ", fmt(p_not_7_or_11_two))
print()
print("PARTE B) Obtener exactamente 3 veces el número 6 en 5 lanzamientos de un dado")
print("  Fórmula binomial: C(5,3) * (1/6)^3 * (5/6)^2")
print(f"  C(5,3) = {comb(n,k)}")
print("  Resultado analítico: ", fmt(p_exact_3_sixes))
print("============================================================\n")


# ============================================================
# Ejercicio 6 Memorias defectuosas
# ============================================================
# Enunciado:
# - Una máquina produce 12,000 memorias diarias.
# - En promedio el 3% son defectuosas.
# - Se seleccionan aleatoriamente 600 memorias.
# - Determinar la probabilidad de que exactamente 12 sean defectuosas.
# ============================================================
# Parámetros del problema
N_total = 12000
p = 0.03
K = int(round(N_total * p))  # 360
n = 600
k = 12

# 1) Hipergeométrica (exacta, sin reemplazo)
hyper_num = comb(K, k) * comb(N_total - K, n - k)
hyper_den = comb(N_total, n)
prob_hipergeometrica = hyper_num / hyper_den

# 2) Binomial (aprox. con reemplazo)
prob_binomial = comb(n, k) * (p ** k) * ((1 - p) ** (n - k))

# 3) Aproximación normal a la binomial (con corrección por continuidad)
mu_bin = n * p
sigma_bin = sqrt(n * p * (1 - p))
def normal_cdf(x, mu, sigma):
    return 0.5 * (1 + erf((x - mu) / (sigma * sqrt(2))))

prob_normal_aprox = normal_cdf(k + 0.5, mu_bin, sigma_bin) - normal_cdf(k - 0.5, mu_bin, sigma_bin)

# Salida
print("Parámetros: N_total = {}, p = {:.4f}, K = {}, n = {}, k = {}".format(N_total, p, K, n, k))
print("-" * 60)
print("1) Probabilidad exacta (Hipergeométrica):")
print("   P(X = {}) = {:.10e}  ({:.8%})".format(k, prob_hipergeometrica, prob_hipergeometrica))
print()
print("2) Probabilidad por Binomial (aprox.):")
print("   P(X = {}) = {:.10e}  ({:.8%})".format(k, prob_binomial, prob_binomial))
print()
print("3) Aproximación Normal (con corrección por continuidad):")
print("   mu = {:.4f}, sigma = {:.6f}".format(mu_bin, sigma_bin))
print("   P(X = {}) ≈ {:.10e}  ({:.8%})".format(k, prob_normal_aprox, prob_normal_aprox))
print("-" * 60)