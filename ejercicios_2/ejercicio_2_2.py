def calcular_total(precios):
    return sum(precios)

def mostrar_productos_caros(nombres, precios):
    print("\n Productos que cuestan más de $50.000")
    hay_caros = False
    for i in range(len(nombres)):
        if precios[i] > 50000:
            print(f"- {nombres[i]}: ${precios[i]:,.0f}")
            hay_caros = True
    if not hay_caros:
        print("Ningún producto supera los $50.000.")

nombres_productos = []
precios_productos = []

cantidad = int(input("¿Cuántos productos desea registrar? "))

for i in range(cantidad):
    print(f"\nProducto #{i + 1}")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio del producto: $"))
    
    nombres_productos.append(nombre)
    precios_productos.append(precio)

print("\n--- Lista de Productos Registrados ---")
for i in range(len(nombres_productos)):
    print(f"{i + 1}. {nombres_productos[i]} - ${precios_productos[i]:,.0f}")

total = calcular_total(precios_productos)
print(f"\nSuma total de los precios: ${total:,.0f}")

mostrar_productos_caros(nombres_productos, precios_productos)