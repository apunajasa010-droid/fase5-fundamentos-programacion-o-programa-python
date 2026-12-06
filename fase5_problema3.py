# Problema 3: Control de inventario y cálculo de reabastecimiento
# Formato de cada fila en la matriz:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a pedir para un artículo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual)
    - Si stock_actual >= stock_minimo: retorna 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def procesar_inventario(inventario: list[list]) -> list[tuple[str, int]]:
    """
    Recorre la matriz de inventario y devuelve una lista de tuplas
    con (nombre_articulo, cantidad_a_pedir).
    """
    solicitudes = []
    for articulo in inventario:
        # articulo[0] = Código
        # articulo[1] = Nombre
        # articulo[2] = Stock actual
        # articulo[3] = Stock mínimo requerido
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        solicitudes.append((nombre, cantidad_pedir))

    return solicitudes


def main() -> None:
    matriz_inventario = [
        ["ART-001", "Teclado mecánico", 4, 10],
        ["ART-002", "Mouse inalámbrico", 15, 10],
        ["ART-003", "Monitor 24 pulgadas", 3, 5],
        ["ART-004", "Cable HDMI 2.0", 8, 8],
        ["ART-005", "Memoria USB 64GB", 2, 12],
        ["ART-006", "Base refrigerante", 7, 6],
    ]

    lista_reabastecimiento = procesar_inventario(matriz_inventario)

    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for nombre_articulo, cantidad in lista_reabastecimiento:
        print(f"Artículo: {nombre_articulo} | Cantidad a solicitar: {cantidad}")


if __name__ == "__main__":
    main()