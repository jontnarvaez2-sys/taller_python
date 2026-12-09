def mostrar(nombres, notas):
    for i in range(len(nombres)):
        if notas[i] >= 3.0:
            print(nombres[i], notas[i], "Aprobó")
        else:
            print(nombres[i], notas[i], "Reprobó")

nombres = []
notas = []
for i in range(int(input("¿Cuántos? "))):
    nombres.append(input("Nombre: "))
    notas.append(float(input("Nota: ")))

mostrar(nombres, notas)