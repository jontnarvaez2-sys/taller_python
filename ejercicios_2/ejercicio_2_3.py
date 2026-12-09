def calcular_total_ventas(lista_ventas):
    return sum(lista_ventas)

def contar_ventas_altas(lista_ventas):
    contador = 0
    for venta in lista_ventas:
        if venta > 100000:
            contador += 1
    return contador

ventas = []

cantidad = int(input("¿Cuántas ventas desea registrar? "))

for i in range(cantidad):
    valor = float(input(f"Ingrese el valor de la venta #{i + 1}: $"))
    ventas.append(valor)

total_vendido = calcular_total_ventas(ventas)
ventas_mayores_100k = contar_ventas_altas(ventas)

print("\n--- Resumen de Ventas ---")
print(f"Total vendido: ${total_vendido:,.0f}")
print(f"Cantidad de ventas que superaron los $100.000: {ventas_mayores_100k}")