# ============================================================
# KT Python - Módulo 4: Funciones
# ============================================================
# Una función es un bloque de código reutilizable con nombre.
# Principio: una función = una responsabilidad.

# --- FUNCIÓN BÁSICA ---
def saludar():
    print("¡Hola!")

saludar()   # llamar la función

# --- PARÁMETROS Y RETORNO ---
def sumar(a, b):
    return a + b

resultado = sumar(3, 7)
print(resultado)   # 10

# --- PARÁMETROS CON VALOR DEFAULT ---
def crear_usuario(nombre, rol="viewer", activo=True):
    return {
        "nombre": nombre,
        "rol": rol,
        "activo": activo
    }

# Los defaults se usan si no pasas ese argumento
u1 = crear_usuario("Ana")
u2 = crear_usuario("Bob", rol="admin")
u3 = crear_usuario("Carlos", rol="editor", activo=False)

print(u1)
print(u2)
print(u3)

# --- ARGUMENTOS CON NOMBRE (keyword arguments) ---
# Puedes pasarlos en cualquier orden si usas el nombre
u4 = crear_usuario(activo=True, nombre="Diana", rol="admin")
print(u4)

# --- RETORNAR MÚLTIPLES VALORES ---
# Python permite retornar más de un valor (como tupla)
def min_max(lista):
    return min(lista), max(lista)

minimo, maximo = min_max([3, 1, 4, 1, 5, 9, 2, 6])
print(f"Min: {minimo}, Max: {maximo}")

# --- FUNCIONES COMO ARGUMENTOS (muy útil con pandas) ---
def aplicar_descuento(precio, calcular_descuento):
    descuento = calcular_descuento(precio)
    return precio - descuento

def descuento_10_pct(precio):
    return precio * 0.10

precio_final = aplicar_descuento(100, descuento_10_pct)
print(f"Precio final: ${precio_final}")

# lambda: función anónima de una línea
precio_final2 = aplicar_descuento(200, lambda p: p * 0.15)
print(f"Precio final 2: ${precio_final2}")

# --- DOCSTRINGS: documentar funciones ---
def calcular_imc(peso_kg, altura_m):
    """
    Calcula el Índice de Masa Corporal.

    Args:
        peso_kg: peso en kilogramos
        altura_m: altura en metros

    Returns:
        float con el valor del IMC
    """
    return peso_kg / (altura_m ** 2)

imc = calcular_imc(70, 1.75)
print(f"IMC: {imc:.1f}")

# Ver la documentación de una función:
# help(calcular_imc)

# --- SCOPE: variables locales vs globales ---
contador_global = 0

def incrementar():
    global contador_global      # necesario para modificar una variable global
    contador_global += 1

incrementar()
incrementar()
print(f"Contador: {contador_global}")   # 2

# Regla práctica: evita globals, mejor pasa y retorna valores.

# --- EJEMPLO PRÁCTICO: calcular estadísticas de ventas ---
ventas_mensuales = [120_000, 95_000, 140_000, 88_000, 175_000, 160_000]

def estadisticas(datos):
    """Calcula estadísticas básicas de una lista de números."""
    n = len(datos)
    total = sum(datos)
    promedio = total / n
    maximo = max(datos)
    minimo = min(datos)
    return {
        "total": total,
        "promedio": promedio,
        "maximo": maximo,
        "minimo": minimo,
        "n": n
    }

stats = estadisticas(ventas_mensuales)
print(f"\n--- Estadísticas de Ventas ---")
for clave, valor in stats.items():
    print(f"  {clave:10}: {valor:>12,.0f}")


# ============================================================
# TAREAS
# ============================================================
# 1. Escribe una función `es_par(n)` que retorne True si n es
#    par y False si es impar. Pruébala con varios números.
#
# 2. Escribe una función `calcular_propina(total, porcentaje=15)`
#    que reciba el total de una cuenta y retorne cuánto es
#    la propina. El porcentaje debe tener un default de 15%.
#
# 3. Escribe una función `resumen_lista(numeros)` que reciba
#    una lista y retorne un diccionario con:
#    {"total", "promedio", "maximo", "minimo", "cantidad"}
#    Sin usar pandas, solo Python puro.
#
# 4. Escribe una función `filtrar_mayores(empleados, salario_min)`
#    que reciba la lista de empleados del módulo 2 y un salario
#    mínimo, y retorne solo los empleados que ganan más.
#    Úsala con salario_min=18000.
# ============================================================
