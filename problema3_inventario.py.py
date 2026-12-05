
# Problema 3: Control de inventario y reabastecimiento

# Matriz del inventario:
# [codigo, nombre, stock_actual, stock_minimo]

inventario = [
    [101, "Cuadernos", 5, 20],
    [102, "Lapiceros", 30, 15],
    [103, "Borradores", 3, 10],
    [104, "Carpetas", 8, 12],
    [105, "Reglas", 20, 10]
]


# Funcion para calcular la cantidad que se debe pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Funcion para mostrar el informe de reabastecimiento
def mostrar_informe(datos):

    print("\nINFORME DE REABASTECIMIENTO")
    print("-" * 55)

    print(f"{'Articulo':<18}{'Stock actual':<15}{'Cantidad a pedir':<15}")

    print("-" * 55)

    for articulo in datos:

        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print(f"{nombre:<18}{stock_actual:<15}{cantidad_pedir:<15}")

    print("-" * 55)


# Programa principal
mostrar_informe(inventario)


# Mantener la ventana abierta al finalizar
input("\nPresione Enter para cerrar el programa...")