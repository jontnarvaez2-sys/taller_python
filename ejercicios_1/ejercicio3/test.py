def mostrar(nombres, salarios):
    for i in range(len(nombres)):
        if salarios[i] >= 2000000:
            print(nombres[i], salarios[i], "Salario alto")
        else:
            print(nombres[i], salarios[i], "Salario bajo")

nombres = []
salarios = []
for i in range(int(input("¿Cuántos? "))):
    nombres.append(input("Nombre: "))
    salarios.append(float(input("Salario: ")))

mostrar(nombres, salarios)