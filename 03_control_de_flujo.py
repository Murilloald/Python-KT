# ============================================================
# KT Python - Módulo 3: Control de Flujo
# ============================================================

# --- IF / ELIF / ELSE ---
edad = 20

if edad < 18:
    print("Menor de edad")
elif edad < 65:
    print("Adulto")
else:
    print("Adulto mayor")

# Operadores de comparación: ==, !=, <, >, <=, >=
# Operadores lógicos: and, or, not
temperatura = 28
llueve = False

if temperatura > 25 and not llueve:
    print("Buen día para salir")

# Verificar si algo está en una lista/string
rol = "admin"
roles_permitidos = ["admin", "superuser"]

if rol in roles_permitidos:
    print("Acceso concedido")

# Forma corta (ternario): valor_si_true if condicion else valor_si_false
estado = "activo" if edad >= 18 else "inactivo"
print(estado)

# --- FOR (recorrer elementos) ---
# Recorrer una lista
colores = ["rojo", "verde", "azul"]
for color in colores:
    print(f"  Color: {color}")

# Recorrer con índice (enumerate)
for i, color in enumerate(colores):
    print(f"  {i}: {color}")

# Recorrer un rango de números
print("\nNúmeros del 1 al 5:")
for n in range(1, 6):       # range(inicio, fin_exclusivo)
    print(f"  {n}")

print("\nPares del 0 al 10:")
for n in range(0, 11, 2):   # range(inicio, fin, paso)
    print(f"  {n}")

# Recorrer un diccionario
ventas = {"Ene": 120, "Feb": 95, "Mar": 140}
total = 0
for mes, monto in ventas.items():
    print(f"  {mes}: ${monto:,}")
    total += monto
print(f"  Total: ${total:,}")

# --- WHILE (repetir mientras se cumpla una condición) ---
contador = 0
while contador < 5:
    print(f"  Contador: {contador}")
    contador += 1   # IMPORTANTE: siempre avanzar, sino loop infinito

# --- BREAK y CONTINUE ---
print("\nBuscando el primer número divisible entre 7:")
for n in range(1, 100):
    if n % 7 == 0:
        print(f"  Encontrado: {n}")
        break   # sale del for inmediatamente

print("\nNúmeros impares del 1 al 10:")
for n in range(1, 11):
    if n % 2 == 0:
        continue    # salta al siguiente, no ejecuta el print
    print(f"  {n}")

# --- LIST COMPREHENSION (forma pythónica de crear listas) ---
# Equivalente a un for que construye una lista, en una sola línea.

# Forma normal:
cuadrados = []
for n in range(1, 6):
    cuadrados.append(n ** 2)

# Forma pythónica (list comprehension):
cuadrados = [n ** 2 for n in range(1, 6)]
print(f"\nCuadrados: {cuadrados}")

# Con condición:
pares = [n for n in range(1, 21) if n % 2 == 0]
print(f"Pares del 1-20: {pares}")

# Transformar una lista de diccionarios:
empleados = [
    {"nombre": "Ana", "salario": 15000},
    {"nombre": "Bob", "salario": 25000},
]
nombres = [emp["nombre"] for emp in empleados]
print(f"Nombres: {nombres}")


# ============================================================
# TAREAS
# ============================================================
# 1. Pide al usuario un número con input() y determina si es:
#    - Positivo, negativo o cero
#    - Par o impar
#    (Recuerda convertirlo a int)
#
# 2. Imprime la tabla de multiplicar del 7 usando un for
#    con range(). Formato: "7 x 3 = 21"
#
# 3. Usando la lista de ventas mensuales:
#    ventas = [45000, 62000, 38000, 71000, 55000, 49000]
#    - Calcula el total con un for (sin usar sum())
#    - Cuenta cuántos meses superaron 50,000
#    - Imprime solo los meses (índice + 1) que no llegaron a la meta
#
# 4. Con list comprehension, crea una lista con los cubos
#    (n**3) de los números del 1 al 10 que sean impares.
# ============================================================
