# ============================================================
# KT Python - Módulo 1: Variables y Tipos de Datos
# ============================================================
# Una variable es un nombre que guarda un valor en memoria.
# Python detecta el tipo automáticamente (no necesitas declararlo).

# --- TIPOS BÁSICOS ---

# Entero (int): números sin decimales
edad = 25
año = 2026

# Flotante (float): números con decimales
precio = 19.99
temperatura = -3.5

# Cadena de texto (str): texto entre comillas
nombre = "Ana"
apellido = 'García'
mensaje = "Hola, israel mundo"
numero = "123"  

# Booleano (bool): True o False (con mayúscula)
es_activo = True
tiene_deuda = False

# Nulo (None): representa "sin valor"
resultado = None

# --- VER EL TIPO DE UNA VARIABLE ---
print(type(edad))        # <class 'int'>
print(type(precio))      # <class 'float'>
print(type(nombre))      # <class 'str'>
print(type(es_activo))   # <class 'bool'>

# --- OPERACIONES CON NÚMEROS ---
suma        = 10 + 3    # 13
resta       = 10 - 3    # 7
producto    = 10 * 3    # 30
division    = 10 / 3    # 3.333... (siempre float)
division_entera = 10 // 3  # 3 (descarta decimales)
modulo      = 10 % 3    # 1 (residuo de la división)
potencia    = 2 ** 8    # 256

print(suma, resta, producto, division)
print(division_entera, modulo, potencia)

# --- OPERACIONES CON TEXTO (str) ---
nombre_completo = nombre + " " + apellido   # concatenar
print(nombre_completo)  # Ana García

# f-string: la forma más cómoda de insertar variables en texto
print(f"Hola, me llamo {nombre} y tengo {edad} años.")
print(f"El precio con IVA es: ${precio * 1.16:.2f}")  # :.2f = 2 decimales

# Métodos útiles de strings
texto = "  Hola Mundo  "
print(texto.strip())       # quita espacios al inicio/fin
print(texto.lower())       # todo minúsculas
print(texto.upper())       # todo mayúsculas
print(texto.replace("Mundo", "Python"))
print("Mundo" in texto)    # True si "Mundo" está dentro

# --- CONVERSIÓN DE TIPOS ---
numero_str = "42"
numero_int = int(numero_str)    # str -> int
numero_float = float(numero_str)  # str -> float
de_vuelta   = str(numero_int)   # int -> str

print(numero_int + 8)   # 50
print(f"El número es: {de_vuelta}")

# --- ENTRADA DEL USUARIO (descomenta para probar) ---
nombre_usuario = input("¿Cómo te llamas? ")
print(f"Hola, {nombre_usuario}!")


# ============================================================
# TAREAS
# ============================================================
# 1. Crea variables con tu nombre, edad y ciudad. Imprime una
#    oración usando f-string que las combine.
#
# 2. Dado el precio de un producto (ejemplo: 850.0), calcula:
#    - El precio con IVA (16%)
#    - El precio con descuento del 10%
#    Imprime ambos con 2 decimales.
#
# 3. Declara una variable texto = "  Python es genial  "
#    y usando métodos de string:
#    - Quítale los espacios
#    - Ponla en mayúsculas
#    - Reemplaza "genial" por "poderoso"
#    - Verifica si la palabra "Python" está dentro del texto
#
# 4. Pide al usuario su nombre y edad con input(), luego imprime:
#    "Hola [nombre], en 10 años tendrás [edad+10] años."
#    (Recuerda convertir la edad a int)
# ============================================================
