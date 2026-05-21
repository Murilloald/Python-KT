# ============================================================
# KT Python - Módulo 2: Estructuras de Datos
# ============================================================

# --- LISTAS (list) ---
# Colección ordenada, puede tener duplicados, se puede modificar.

frutas = ["manzana", "banana", "naranja"]
numeros = [1, 2, 3, 4, 5]
mixta   = [1, "hola", True, 3.14]   # puede mezclar tipos

# Acceder por índice (empieza en 0)
print(frutas[0])    # manzana
print(frutas[-1])   # naranja (último elemento)
print(frutas[1:3])  # ['banana', 'naranja'] (slice)

# Modificar
frutas[1] = "mango"
frutas.append("uva")       # agregar al final
frutas.insert(1, "kiwi")   # insertar en posición
frutas.remove("manzana")   # eliminar por valor
ultimo = frutas.pop()      # eliminar y devolver el último

print(frutas)
print(f"Total de frutas: {len(frutas)}")

# Ordenar
numeros_desordenados = [5, 2, 8, 1, 9, 3]
numeros_desordenados.sort()            # ordena en lugar (modifica la lista)
ordenados = sorted([5, 2, 8, 1])      # devuelve nueva lista ordenada
print(numeros_desordenados)
print(ordenados)

# --- DICCIONARIOS (dict) ---
# Pares clave-valor. Como una tabla con columnas con nombre.

persona = {
    "nombre": "Carlos",
    "edad": 30,
    "ciudad": "CDMX",
    "activo": True
}

# Acceder por clave
print(persona["nombre"])          # Carlos
print(persona.get("edad"))        # 30
print(persona.get("email", "N/A"))  # N/A (default si no existe)

# Modificar / agregar
persona["email"] = "carlos@ejemplo.com"
persona["edad"] = 31

# Eliminar
del persona["activo"]

# Recorrer
for clave, valor in persona.items():
    print(f"  {clave}: {valor}")

# Claves y valores por separado
print(list(persona.keys()))
print(list(persona.values()))

# --- TUPLAS (tuple) ---
# Como una lista pero INMUTABLE (no se puede cambiar después de crear).
# Útil para datos que no deben cambiar: coordenadas, colores RGB, etc.

coordenadas = (19.4326, -99.1332)   # lat/lon de CDMX
color_rojo  = (255, 0, 0)

print(coordenadas[0])   # 19.4326
# coordenadas[0] = 0   # ERROR: las tuplas no se modifican

# --- SETS (conjunto) ---
# Colección SIN duplicados, SIN orden.
# Útil para verificar si algo existe o quitar duplicados.

paises = {"México", "Colombia", "Argentina", "México"}  # el duplicado se ignora
print(paises)  # {'México', 'Colombia', 'Argentina'}

paises.add("Chile")
paises.discard("Colombia")
print("México" in paises)   # True

# Quitar duplicados de una lista:
lista_con_dup = [1, 2, 2, 3, 3, 3, 4]
sin_duplicados = list(set(lista_con_dup))
print(sin_duplicados)

# --- LISTAS DE DICCIONARIOS (muy común en análisis de datos) ---
empleados = [
    {"nombre":  "Brando",   "depto": "Developer",   "salario": 15000},
    {"nombre":  "Vlad",     "depto": "Developer",   "salario": 25000},
    {"nombre":  "Manuel",   "depto": "Analista",    "salario": 18000},
    {"nombre":  "Israel",   "depto": "Analista",    "salario": 22000},
]

print(f"\nEmpleados de Ventas:")
for emp in empleados:
    if emp["depto"] == "Ventas":
        print(f"  {emp['nombre']}: ${emp['salario']:,}")


# ============================================================
# TAREAS
# ============================================================
# 1. Crea una lista con 5 de tus películas favoritas.
#    - Agrega una más al final
#    - Elimina la segunda película
#    - Imprime la lista ordenada alfabéticamente
#
# 2. Crea un diccionario con tus datos: nombre, edad, ciudad,
#    trabajo. Agrega una clave "habilidades" cuyo valor sea
#    una lista con al menos 3 habilidades tuyas.
#    Imprime cada clave y valor con un for.
#
# 3. Tienes esta lista con duplicados:
#    numeros = [4, 7, 2, 7, 1, 4, 9, 2, 7, 3]
#    - Elimina los duplicados usando un set
#    - Imprime cuántos números únicos hay
#    - Imprime si el número 5 está en la lista original
#
# 4. Usa la lista de empleados del ejemplo (o crea la tuya)
#    y calcula el salario promedio de los empleados de "Tech".
# ============================================================
