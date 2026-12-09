def mostrar(productos, cantidades):
    for i in range(len(productos)):
        if cantidades[i] == 0:
            print(productos[i], "AGOTADO")
        else:
            print(productos[i], cantidades[i], "Disponible")

productos = []
cantidades = []
for i in range(int(input("¿Cuántos? "))):
    productos.append(input("Producto: "))
    cantidades.append(int(input("Cantidad: ")))

mostrar(productos, cantidades)