# ============================================================
# KT Python - Módulo 8: Proyecto Final
# ============================================================
# Analizador de ventas que integra todo lo aprendido:
#   - Variables y tipos
#   - Estructuras de datos
#   - Control de flujo
#   - Funciones
#   - Librerías (os, json, datetime, pandas)
#   - Manejo de errores
# ============================================================

import os
import json
import datetime
import pandas as pd

# ============================================================
# CONFIGURACIÓN
# ============================================================
CARPETA_SALIDA = "data/output"
ARCHIVO_REPORTE = os.path.join(CARPETA_SALIDA, "reporte_ventas.json")
META_MENSUAL = 50_000

# ============================================================
# DATOS DE ENTRADA (simulan un CSV o base de datos)
# ============================================================
VENTAS_RAW = [
    {"fecha": "2026-01-05", "vendedor": "Ana",   "region": "Norte", "producto": "Laptop",  "monto": 25000, "unidades": 2},
    {"fecha": "2026-01-12", "vendedor": "Bob",   "region": "Sur",   "producto": "Mouse",   "monto":  3000, "unidades": 20},
    {"fecha": "2026-01-20", "vendedor": "Ana",   "region": "Norte", "producto": "Monitor", "monto": 12000, "unidades": 3},
    {"fecha": "2026-01-28", "vendedor": "Clara", "region": "Centro","producto": "Laptop",  "monto": 30000, "unidades": 3},
    {"fecha": "2026-02-08", "vendedor": "Bob",   "region": "Sur",   "producto": "Teclado", "monto":  2200, "unidades": 8},
    {"fecha": "2026-02-14", "vendedor": "Ana",   "region": "Norte", "producto": "Laptop",  "monto": 27500, "unidades": 2},
    {"fecha": "2026-02-20", "vendedor": "Diego", "region": "Sur",   "producto": "Monitor", "monto": 14000, "unidades": 4},
    {"fecha": "2026-02-25", "vendedor": "Clara", "region": "Centro","producto": "Laptop",  "monto": 32000, "unidades": 3},
    {"fecha": "2026-03-03", "vendedor": "Bob",   "region": "Sur",   "producto": "Laptop",  "monto": 22000, "unidades": 2},
    {"fecha": "2026-03-10", "vendedor": "Diego", "region": "Sur",   "producto": "Mouse",   "monto":  1800, "unidades": 12},
    {"fecha": "2026-03-18", "vendedor": "Ana",   "region": "Norte", "producto": "Teclado", "monto":  2500, "unidades": 5},
    {"fecha": "2026-03-22", "vendedor": "Clara", "region": "Centro","producto": "Monitor", "monto": 16000, "unidades": 5},
    {"fecha": "2026-03-30", "vendedor": "Diego", "region": "Sur",   "producto": "Laptop",  "monto": None,  "unidades": 1},  # dato faltante
    {"fecha": "INVALIDA",   "vendedor": "Bob",   "region": "Sur",   "producto": "Mouse",   "monto":  900,  "unidades": 6},  # fecha inválida
]

# ============================================================
# FUNCIONES
# ============================================================

def limpiar_datos(registros_raw):
    """
    Valida y limpia los registros crudos.
    Retorna (registros_validos, errores).
    """
    validos = []
    errores = []

    for i, r in enumerate(registros_raw):
        try:
            fecha = datetime.datetime.strptime(r["fecha"], "%Y-%m-%d").date()
            monto = float(r["monto"])   # lanza TypeError si es None, ValueError si es texto

            validos.append({
                "fecha": fecha,
                "mes": fecha.strftime("%Y-%m"),
                "mes_nombre": fecha.strftime("%B %Y"),
                "vendedor": r["vendedor"],
                "region": r["region"],
                "producto": r["producto"],
                "monto": monto,
                "unidades": int(r["unidades"]),
            })

        except (ValueError, TypeError) as e:
            errores.append({"fila": i + 1, "datos": r, "error": str(e)})

    return validos, errores


def calcular_estadisticas(df):
    """Calcula estadísticas generales del DataFrame."""
    return {
        "total_ventas": float(df["monto"].sum()),
        "num_transacciones": len(df),
        "ticket_promedio": float(df["monto"].mean()),
        "venta_maxima": float(df["monto"].max()),
        "venta_minima": float(df["monto"].min()),
        "unidades_totales": int(df["unidades"].sum()),
    }


def ranking_vendedores(df):
    """Retorna lista de vendedores ordenados por total de ventas."""
    ranking = (
        df.groupby("vendedor")
        .agg(total=("monto", "sum"), transacciones=("monto", "count"))
        .reset_index()
        .sort_values("total", ascending=False)
    )
    return ranking.to_dict("records")


def ventas_por_mes(df, meta_mensual):
    """Calcula ventas mensuales y si se alcanzó la meta."""
    por_mes = df.groupby("mes")["monto"].sum().reset_index()
    por_mes.columns = ["mes", "total"]
    por_mes["meta_alcanzada"] = por_mes["total"] >= meta_mensual
    return por_mes.to_dict("records")


def producto_mas_vendido(df):
    """Retorna el producto con mayor monto total."""
    por_producto = df.groupby("producto")["monto"].sum()
    return por_producto.idxmax()


def imprimir_seccion(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo.upper()}")
    print('=' * 50)


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

def main():
    print("Analizador de Ventas Q1 2026")
    print(f"Ejecutado: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}")

    # 1. Preparar carpeta de salida
    os.makedirs(CARPETA_SALIDA, exist_ok=True)

    # 2. Limpiar datos
    imprimir_seccion("1. Limpieza de datos")
    validos, errores = limpiar_datos(VENTAS_RAW)
    print(f"  Registros válidos:  {len(validos)}")
    print(f"  Registros con error: {len(errores)}")

    if errores:
        print("\n  Registros problemáticos:")
        for e in errores:
            print(f"    Fila {e['fila']}: {e['error']}")
            print(f"    Datos: {e['datos']}")

    if not validos:
        print("No hay datos válidos para analizar.")
        return

    # 3. Crear DataFrame
    df = pd.DataFrame(validos)

    # 4. Estadísticas generales
    imprimir_seccion("2. Estadísticas generales")
    stats = calcular_estadisticas(df)
    for clave, valor in stats.items():
        if isinstance(valor, float):
            print(f"  {clave:25}: ${valor:>12,.0f}")
        else:
            print(f"  {clave:25}: {valor:>13,}")

    # 5. Ranking de vendedores
    imprimir_seccion("3. Ranking de vendedores")
    ranking = ranking_vendedores(df)
    for i, v in enumerate(ranking, 1):
        print(f"  {i}. {v['vendedor']:10} ${v['total']:>10,.0f}  ({v['transacciones']} ventas)")

    # 6. Ventas por mes
    imprimir_seccion("4. Ventas mensuales")
    meses = ventas_por_mes(df, META_MENSUAL)
    for m in meses:
        check = "✓" if m["meta_alcanzada"] else "✗"
        print(f"  {check} {m['mes']}  ${m['total']:>10,.0f}  (meta: ${META_MENSUAL:,})")

    # 7. Producto estrella
    imprimir_seccion("5. Producto más vendido")
    estrella = producto_mas_vendido(df)
    print(f"  {estrella}")

    # 8. Guardar reporte JSON
    imprimir_seccion("6. Guardando reporte")
    reporte = {
        "generado_en": datetime.datetime.now().isoformat(),
        "meta_mensual": META_MENSUAL,
        "registros_validos": len(validos),
        "registros_con_error": len(errores),
        "estadisticas": stats,
        "ranking_vendedores": ranking,
        "ventas_por_mes": meses,
        "producto_estrella": estrella,
    }

    with open(ARCHIVO_REPORTE, "w", encoding="utf-8") as f:
        json.dump(reporte, f, indent=2, ensure_ascii=False, default=str)

    print(f"  Reporte guardado en: {ARCHIVO_REPORTE}")

    # 9. Guardar CSV limpio
    df.to_csv(os.path.join(CARPETA_SALIDA, "ventas_limpias.csv"), index=False, encoding="utf-8-sig")
    print(f"  CSV guardado en: {CARPETA_SALIDA}/ventas_limpias.csv")

    print("\n✓ Análisis completado.\n")


if __name__ == "__main__":
    main()


# ============================================================
# TAREAS FINALES
# ============================================================
# Modifica o extiende el proyecto con los siguientes cambios:
#
# 1. Agrega al reporte una sección "top_3_ventas" con las
#    3 transacciones de mayor monto (vendedor, producto, monto).
#
# 2. Agrega una función `alerta_vendedor(df, meta)` que
#    identifique qué vendedores NO alcanzaron la meta total
#    de ventas en el trimestre e imprima un aviso por cada uno.
#    Usa meta = 40_000.
#
# 3. Agrega una columna "trimestre_ok" al CSV de salida que
#    sea True si el vendedor superó 40,000 en el trimestre,
#    y False si no. (Tip: calcula el total por vendedor con
#    groupby, luego haz un merge con el df original.)
#
# 4. RETO: Modifica `limpiar_datos()` para que también
#    rechace registros donde `unidades` sea 0 o negativo,
#    y agrega ese caso a VENTAS_RAW para probarlo.
# ============================================================
