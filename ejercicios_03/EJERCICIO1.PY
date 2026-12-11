
nombres = []
notas = []

cantidad = int(input("Cuantos estudiantes desea registrar: "))

for i in range(cantidad):
    nombre = input("Ingrese el nombre del estudiante: ")
    nota = float(input("Ingrese la nota: "))

    nombres.append(nombre)
    notas.append(nota)


def mostrar_estudiantes(nombres, notas):
    for i in range(len(nombres)):
        print("Estudiante:", nombres[i])
        print("Nota:", notas[i])

        if notas[i] >= 3.0:
            print("Aprobo")
        else:
            print("Reprobo")


mostrar_estudiantes(nombres, notas)
