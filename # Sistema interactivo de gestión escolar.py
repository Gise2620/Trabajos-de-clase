# Sistema interactivo de gestión escolar

estudiantes = []

# Tupla con datos de la escuela
escuela = ("Preparatoria ABC", "Ciudad de México", 2025)

def agregar_estudiante():
    nombre = input("Nombre del estudiante: ")
    edad = int(input("Edad: "))

    materias = []
    notas = []

    cantidad = int(input("¿Cuántas materias tiene? "))

    for i in range(cantidad):
        materia = input(f"Materia {i+1}: ")
        nota = float(input(f"Calificación de {materia}: "))

        materias.append(materia)
        notas.append(nota)

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "materias": materias,
        "notas": notas
    }

    estudiantes.append(estudiante)
    print("Estudiante agregado correctamente.")

def listar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    for e in estudiantes:
        print(f"\nNombre: {e['nombre']}")
        print(f"Edad: {e['edad']}")
        print("Materias:", ", ".join(e['materias']))

def buscar_estudiante():
    nombre = input("Nombre a buscar: ")

    for e in estudiantes:
        if e["nombre"].lower() == nombre.lower():
            print("\nEstudiante encontrado")
            print("Nombre:", e["nombre"])
            print("Edad:", e["edad"])
            print("Materias:", e["materias"])
            print("Notas:", e["notas"])
            return

    print("Estudiante no encontrado.")

def calcular_medias():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    for e in estudiantes:
        promedio = sum(e["notas"]) / len(e["notas"])
        estado = "Aprobado" if promedio >= 6 else "Reprobado"

        print(f"{e['nombre']} -> Promedio: {promedio:.2f} ({estado})")

def mostrar_asignaturas_unicas():
    asignaturas = set()

    for e in estudiantes:
        asignaturas.update(e["materias"])

    print("\nAsignaturas únicas:")
    for materia in asignaturas:
        print("-", materia)

def mostrar_menu():
    print("\n===== SISTEMA DE GESTIÓN ESCOLAR =====")
    print("Escuela:", escuela[0])
    print("1. Añadir estudiante")
    print("2. Listar estudiantes")
    print("3. Buscar por nombre")
    print("4. Calcular medias")
    print("5. Mostrar asignaturas únicas")
    print("6. Salir")

while True:
    mostrar_menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_estudiante()

    elif opcion == "2":
        listar_estudiantes()

    elif opcion == "3":
        buscar_estudiante()

    elif opcion == "4":
        calcular_medias()

    elif opcion == "5":
        mostrar_asignaturas_unicas()

    elif opcion == "6":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")