# KT Python — De Cero a Análisis de Datos

## Requisitos

- Python 3.8 o superior
- Las dependencias se instalan dentro de un entorno virtual (ver abajo)

## Configuración del entorno virtual

Sigue estos pasos **una sola vez** al clonar el repo:

```powershell
# 1. Crear el entorno virtual
python -m venv venv

# 2. Activarlo
venv\Scripts\activate

# 3. Instalar dependencias
pip install pandas openpyxl
```

Para activar el entorno en sesiones futuras (cada vez que abras la terminal):

```powershell
venv\Scripts\activate
```

Sabrás que está activo cuando veas `(venv)` al inicio del prompt.

> **En VS Code:** abre la paleta de comandos con `Ctrl+Shift+P` → *Python: Select Interpreter* → elige el que diga `venv`.

---

## Estructura del KT

| Archivo | Tema | Tiempo estimado |
|---------|------|----------------|
| `01_variables_y_tipos.py` | Variables, tipos int/float/str/bool, f-strings, conversión de tipos | 20 min |
| `02_estructuras_de_datos.py` | Listas, diccionarios, tuplas, sets | 25 min |
| `03_control_de_flujo.py` | if/elif/else, for, while, break, continue, list comprehension | 25 min |
| `04_funciones.py` | def, parámetros, return, lambda, docstrings, scope | 20 min |
| `05_librerias_builtin.py` | os, json, datetime, math, random | 25 min |
| `06_pandas_intro.py` | DataFrame, filtros, groupby, pivot table, CSV/Excel | 40 min |
| `07_manejo_de_errores.py` | try/except, raise, manejo de archivos con `with` | 20 min |
| `08_proyecto_final.py` | **Proyecto integrador**: análisis de ventas Q1 | 30 min |

**Total estimado: ~3 horas**

## Cómo seguir el KT

1. Configura el entorno virtual (ver arriba)
2. Abre cada archivo en orden en VS Code
3. Lee el código con sus comentarios
4. Córrelo desde la terminal: `python 01_variables_y_tipos.py`
5. Modifica valores y experimenta

## Tareas

Cada módulo tiene una sección `# TAREAS` al final con ejercicios prácticos.
Guarda tus soluciones en una carpeta `resultados/` (no se sube al repo).

## Correr el proyecto final

```powershell
python 08_proyecto_final.py
```

Genera en `data/output/`:
- `reporte_ventas.json` — análisis completo en JSON
- `ventas_limpias.csv` — datos validados y limpios
