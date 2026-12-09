def mostrar_resultados(nombres, notas):
    print("\n--- Resultados de los Estudiantes ---")
    for i in range(len(nombres)):
        if notas[i] >= 3.0:
            estado = "Aprobó"  
        else:
            estado = "Reprobó"
        print(f"Estudiante: {nombres[i]} | Nota: {notas[i]:.1f} | Estado: {estado}")

nombres_estudiantes = []
notas_estudiantes = []

cantidad = int(input("¿Cuántos estudiantes desea registrar? "))

for i in range(cantidad):
    print(f"\nEstudiante #{i + 1}")
    nombre = input("Ingrese el nombre: ")
    nota = float(input("Ingrese la nota (0.0 a 5.0): "))
    
    nombres_estudiantes.append(nombre)
    notas_estudiantes.append(nota)

mostrar_resultados(nombres_estudiantes, notas_estudiantes)