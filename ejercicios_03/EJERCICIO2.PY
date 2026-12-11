
productos = []
precios = []

cantidad = int(input("Cuantos productos desea registrar: "))

for i in range(cantidad):
    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio: "))

    productos.append(nombre)
    precios.append(precio)


def calcular_total(precios):
    total = 0

    for precio in precios:
        total = total + precio

    return total


for i in range(len(productos)):
    print("Producto:", productos[i])
    print("Precio:", precios[i])

    if precios[i] > 50000:
        print("Cuesta mas de $50.000")

print("Total de los productos:", calcular_total(precios))
