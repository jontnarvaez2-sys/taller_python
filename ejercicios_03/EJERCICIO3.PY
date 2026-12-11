
ventas = []

cantidad = int(input("Cuantas ventas desea registrar: "))

for i in range(cantidad):
    valor = float(input("Ingrese el valor de la venta: "))
    ventas.append(valor)


def calcular_total(ventas):
    total = 0

    for venta in ventas:
        total = total + venta

    return total


def contar_ventas(ventas):
    contador = 0

    for venta in ventas:
        if venta > 100000:
            contador = contador + 1

    return contador


print("Ventas registradas:", ventas)
print("Total vendido:", calcular_total(ventas))
print("Ventas superiores a $100.000:", contar_ventas(ventas))
