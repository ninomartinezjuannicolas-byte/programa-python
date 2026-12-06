# Matriz de productos del restaurante
menu = [
    ["Hamburguesa", "Comidas", 18000],
    ["Pizza", "Comidas", 25000],
    ["Limonada", "Bebidas", 12000],
    ["Cafe", "Bebidas", 5000],
    ["Ensalada", "Saludable", 14000],
    ["Malteada", "Bebidas", 15000]
]

# Condiciones de la promocion
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL = 10000
DESCUENTO = 0.15

# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados
print("MENU DEL RESTAURANTE CON PROMOCIONES")
print("--------------------------------------")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))
    print("--------------------------------------")
