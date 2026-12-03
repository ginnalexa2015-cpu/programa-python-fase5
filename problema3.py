# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 3
# Estudiante: Ginna Alexandra Parada Beltrán


def calcular_reabastecimiento(stock_actual, stock_minimo):
    """Determina la cantidad exacta a pedir para un artículo según su stock."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz con al menos 5 artículos:
# Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["ART-01", "Teclado inalámbrico", 12, 15],
    ["ART-02", "Mouse óptico", 25, 20],
    ["ART-03", "Monitor 24 pulgadas", 4, 10],
    ["ART-04", "Cable HDMI 2m", 30, 30],
    ["ART-05", "Memoria USB 64GB", 8, 18],
]


def generar_informe(matriz_inventario):
    """Recorre la matriz y muestra el nombre de cada artículo y la cantidad a solicitar."""
    print("=== INFORME DE REABASTECIMIENTO DE INVENTARIO ===\n")
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)

        print(f"Artículo: {nombre} ({codigo})")
        print(
            f"  - Stock actual: {stock_actual} | Stock mínimo: {stock_minimo}"
        )
        print(f"  - Cantidad exacta a solicitar: {cantidad_pedir} unidades\n")


if __name__ == "__main__":
    generar_informe(inventario)
