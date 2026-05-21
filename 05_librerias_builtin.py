# ============================================================
# KT Python - Módulo 5: Librerías Built-in (vienen con Python)
# ============================================================
# No necesitas instalar nada. Solo importar.

import os
import json
import datetime
import math
import random

# ============================================================
# OS: interactuar con el sistema de archivos
# ============================================================
print("=== OS ===")

directorio_actual = os.getcwd()
print(f"Directorio actual: {directorio_actual}")

# Listar archivos de un directorio
archivos = os.listdir(".")
print(f"Archivos en este folder: {archivos}")

# Construir rutas de forma segura (maneja / vs \ automáticamente)
ruta = os.path.join("data", "ventas", "2026.csv")
print(f"Ruta: {ruta}")

# Verificar si existe un archivo o carpeta
print(f"¿Existe 'data'? {os.path.exists('data')}")

# Crear carpeta (exist_ok=True no falla si ya existe)
os.makedirs("data/output", exist_ok=True)
print("Carpeta 'data/output' creada.")

# Variables de entorno
usuario_so = os.environ.get("USERNAME", "desconocido")
print(f"Usuario del SO: {usuario_so}")

# ============================================================
# JSON: leer y escribir JSON
# ============================================================
print("\n=== JSON ===")

# Dict de Python -> string JSON
datos = {
    "nombre": "Ana",
    "edad": 30,
    "hobbies": ["leer", "correr"],
    "activo": True
}

json_str = json.dumps(datos, indent=2, ensure_ascii=False)
print(json_str)

# String JSON -> dict de Python
json_entrada = '{"producto": "laptop", "precio": 15000}'
objeto = json.loads(json_entrada)
print(f"Producto: {objeto['producto']}, Precio: ${objeto['precio']:,}")

# Guardar JSON en archivo
with open("data/output/ejemplo.json", "w", encoding="utf-8") as f:
    json.dump(datos, f, indent=2, ensure_ascii=False)
print("Archivo JSON guardado.")

# Leer JSON de archivo
with open("data/output/ejemplo.json", "r", encoding="utf-8") as f:
    datos_leidos = json.load(f)
print(f"Datos leídos: {datos_leidos['nombre']}")

# ============================================================
# DATETIME: fechas y tiempos
# ============================================================
print("\n=== DATETIME ===")

hoy = datetime.date.today()
ahora = datetime.datetime.now()

print(f"Hoy: {hoy}")
print(f"Ahora: {ahora}")
print(f"Año: {ahora.year}, Mes: {ahora.month}, Día: {ahora.day}")

# Formatear fechas
fecha_formateada = ahora.strftime("%d/%m/%Y %H:%M")
print(f"Formateado: {fecha_formateada}")

# Parsear string a fecha
fecha_str = "2026-01-15"
fecha_obj = datetime.datetime.strptime(fecha_str, "%Y-%m-%d")
print(f"Parseado: {fecha_obj.date()}")

# Aritmética de fechas (timedelta)
en_30_dias = hoy + datetime.timedelta(days=30)
hace_1_año = hoy - datetime.timedelta(days=365)
print(f"En 30 días: {en_30_dias}")
print(f"Hace 1 año: {hace_1_año}")

diferencia = datetime.date(2026, 12, 31) - hoy
print(f"Días hasta fin de año: {diferencia.days}")

# ============================================================
# MATH: operaciones matemáticas
# ============================================================
print("\n=== MATH ===")

print(f"Pi: {math.pi:.4f}")
print(f"Raíz de 144: {math.sqrt(144)}")
print(f"Redondear hacia arriba 3.1: {math.ceil(3.1)}")
print(f"Redondear hacia abajo 3.9: {math.floor(3.9)}")
print(f"Valor absoluto de -42: {math.fabs(-42)}")
print(f"log10 de 1000: {math.log10(1000)}")

# ============================================================
# RANDOM: números aleatorios (útil para pruebas/simulaciones)
# ============================================================
print("\n=== RANDOM ===")

print(f"Número entre 1 y 100: {random.randint(1, 100)}")
print(f"Float entre 0 y 1: {random.random():.4f}")

frutas = ["manzana", "banana", "naranja", "uva"]
print(f"Fruta aleatoria: {random.choice(frutas)}")

# Mezclar una lista (modifica en lugar)
numeros = list(range(1, 11))
random.shuffle(numeros)
print(f"Lista mezclada: {numeros}")

# Muestra aleatoria sin repetición
muestra = random.sample(range(1, 50), 6)
print(f"Muestra de 6 números: {sorted(muestra)}")


# ============================================================
# TAREAS
# ============================================================
# 1. Usando `os`, imprime todos los archivos .py que hay en
#    el directorio actual. Tip: os.listdir() + endswith(".py")
#
# 2. Crea un diccionario con 3 contactos (nombre, teléfono,
#    email) y guárdalo como JSON en "data/output/contactos.json".
#    Luego léelo e imprime el nombre y email de cada uno.
#
# 3. Calcula cuántos días han pasado desde tu fecha de
#    nacimiento hasta hoy usando datetime.
#
# 4. Simula el lanzamiento de un dado (1-6) 100 veces con
#    random y cuenta cuántas veces salió cada número.
#    Imprime los resultados como un diccionario.
# ============================================================
