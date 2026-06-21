# Registro de estudiantes 
estudiantes = []

cantidad = int(input("¿Cuántos estudiantes deseas registrar? "))

for i in range(cantidad):
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))

    notas = []
    for j in range(3):
        nota = float(input(f"Nota {j+1}: "))
        notas.append(nota)

    promedio = sum(notas) / len(notas)

    estudiantes.append({
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    })

print("\nResultados:")
for e in estudiantes:
    estado = "Aprobado" if e["promedio"] >= 6 else "Reprobado"
    print(e["nombre"], "- Promedio:", round(e["promedio"], 2), "-", estado)