# ============================================================
# KT Python - Módulo 7: Manejo de Errores
# ============================================================

# --- EL PROBLEMA ---
# Sin manejo de errores, un error detiene todo el programa:
# numero = int("abc")   # ValueError: invalid literal...

# --- TRY / EXCEPT ---
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Error: no se puede dividir entre cero.")

# Capturar el mensaje del error
try:
    numero = int("abc")
except ValueError as e:
    print(f"Error de tipo: {e}")

# Múltiples tipos de error
def leer_numero(texto):
    try:
        return int(texto)
    except ValueError:
        print(f"'{texto}' no es un número válido.")
        return None
    except TypeError:
        print("Se esperaba un string, no None.")
        return None

print(leer_numero("42"))    # 42
print(leer_numero("abc"))   # None
print(leer_numero(None))    # None

# --- ELSE y FINALLY ---
# else: se ejecuta si NO hubo excepción
# finally: se ejecuta SIEMPRE (con o sin error) — ideal para cerrar recursos

def dividir(a, b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("  División por cero.")
        return None
    else:
        print(f"  Resultado: {resultado}")
        return resultado
    finally:
        print("  (operación terminada)")   # siempre se ejecuta

dividir(10, 2)
dividir(10, 0)

# --- LANZAR TUS PROPIOS ERRORES ---
def calcular_descuento(precio, porcentaje):
    if precio < 0:
        raise ValueError(f"El precio no puede ser negativo: {precio}")
    if not 0 <= porcentaje <= 100:
        raise ValueError(f"El porcentaje debe estar entre 0 y 100: {porcentaje}")
    return precio * (1 - porcentaje / 100)

try:
    print(calcular_descuento(1000, 10))    # 900.0
    print(calcular_descuento(-500, 10))    # lanza ValueError
except ValueError as e:
    print(f"Datos inválidos: {e}")

# --- MANEJO DE ARCHIVOS CON WITH ---
# "with" cierra el archivo automáticamente, incluso si hay error.

# Escribir
with open("data/output/prueba.txt", "w", encoding="utf-8") as f:
    f.write("Línea 1\n")
    f.write("Línea 2\n")
    f.write("Línea 3\n")

# Leer todo
with open("data/output/prueba.txt", "r", encoding="utf-8") as f:
    contenido = f.read()
print(contenido)

# Leer línea por línea (eficiente para archivos grandes)
with open("data/output/prueba.txt", "r", encoding="utf-8") as f:
    for linea in f:
        print(f"  >> {linea.strip()}")

# Leer archivo que puede no existir
def leer_archivo_seguro(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"El archivo no existe: {ruta}")
        return None

contenido = leer_archivo_seguro("data/output/no_existe.txt")

# --- EJEMPLO PRÁCTICO: procesar datos con errores ---
registros_raw = [
    {"id": 1, "nombre": "Ana",   "ventas": "15000"},
    {"id": 2, "nombre": "Bob",   "ventas": "abc"},      # dato inválido
    {"id": 3, "nombre": "Clara", "ventas": None},       # dato nulo
    {"id": 4, "nombre": "Diego", "ventas": "22000"},
]

registros_limpios = []
errores = []

for r in registros_raw:
    try:
        ventas = float(r["ventas"])
        registros_limpios.append({"id": r["id"], "nombre": r["nombre"], "ventas": ventas})
    except (ValueError, TypeError) as e:
        errores.append({"id": r["id"], "nombre": r["nombre"], "error": str(e)})

print(f"\nRegistros válidos: {len(registros_limpios)}")
for r in registros_limpios:
    print(f"  {r['nombre']}: ${r['ventas']:,.0f}")

print(f"\nRegistros con error: {len(errores)}")
for e in errores:
    print(f"  ID {e['id']} ({e['nombre']}): {e['error']}")


# ============================================================
# TAREAS
# ============================================================
# 1. Escribe una función `dividir_seguro(a, b)` que maneje
#    ZeroDivisionError y retorne None en lugar de tronar.
#    Pruébala con dividir_seguro(10, 2) y dividir_seguro(5, 0).
#
# 2. Pide al usuario un número entero con input().
#    Maneja el caso en que escriba algo que no sea número
#    (ValueError) e imprime un mensaje amigable en lugar
#    de mostrar el error de Python.
#
# 3. Crea un archivo "data/output/notas.txt" y escribe en él
#    3 líneas de texto. Luego léelo e imprime cada línea
#    numerada: "1. Primera línea", "2. Segunda línea", etc.
#
# 4. RETO: Escribe una función `cargar_json_seguro(ruta)`
#    que intente leer un archivo JSON y retorne el objeto si
#    existe, o un diccionario vacío {} si el archivo no existe
#    o el JSON es inválido. Pruébala con un archivo que sí
#    exista y con una ruta inventada.
# ============================================================
