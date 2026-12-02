# PROBLEMA 3: CONTROL DE INVENTARIO Y REABASTECIMIENTO
# Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad
# Matriz con la informacion de los articulos
inventario = [
    [101, "Harina", 10, 30],
    [102, "Azucar", 25, 20],
    [103, "Levadura", 5, 15],
    [104, "Sal", 8, 20],
    [105, "Mantequilla", 40, 25]
]
# Mostrar resultados del inventario
print("CONTROL DE INVENTARIO Y REABASTECIMIENTO")
print("-----------------------------------------")
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)
    print("-----------------------------------------")
