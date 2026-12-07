cat << 'EOF' > practica1.py
import sys
import certifi
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

MONGO_URI = "mongodb+srv://clase1:prueba1@cluster-prueba.o7vbfpl.mongodb.net/?appName=CLUSTER-PRUEBA"
DATABASE_NAME = "ed1"
COLLECTION_NAME = "JMGV"  # Nombre de carpeta actualizado a tus iniciales

def conectar():
    try:
        cliente = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
        cliente.admin.command('ping')
        print("\n Conexión exitosa a MongoDB Atlas.")
        print(f" Base de datos: {DATABASE_NAME} | Colección (Carpeta): {COLLECTION_NAME}")
        db = cliente[DATABASE_NAME]
        coleccion = db[COLLECTION_NAME]
        return coleccion
    except ConnectionFailure as e:
        print(f"\n Error de conexión: {e}")
        sys.exit(1)

def crear_estudiante(coleccion):
    print("\n--- 1. AGREGAR ESTUDIANTE ---")
    matricula = input("Matrícula: ")
    nombre = input("Nombre completo: ")
    carrera = input("Carrera: ")
    try:
        edad = int(input("Edad: "))
    except ValueError:
        print("La edad debe ser un número entero.")
        return

    estudiante = {
        "matricula": matricula,
        "nombre": nombre,
        "carrera": carrera,
        "edad": edad
    }

    resultado = coleccion.insert_one(estudiante)
    print(f" Estudiante guardado con el ID: {resultado.inserted_id}")

def consultar_un_estudiante(coleccion):
    print("\n--- 2. CONSULTAR UN ESTUDIANTE ---")
    matricula = input("Ingresa la matrícula a buscar: ")
    estudiante = coleccion.find_one({"matricula": matricula})

    if estudiante:
        print("\nDatos del estudiante:")
        print(f"  Matrícula: {estudiante.get('matricula')}")
        print(f"  Nombre: {estudiante.get('nombre')}")
        print(f"  Carrera: {estudiante.get('carrera')}")
        print(f"  Edad: {estudiante.get('edad')}")
    else:
        print(" No se encontró ningún estudiante.")

def consultar_todos(coleccion):
    print("\n--- 3. LISTA GENERAL DE ESTUDIANTES ---")
    estudiantes = list(coleccion.find())

    if not estudiantes:
        print("La colección está vacía.")
        return

    for idx, est in enumerate(estudiantes, 1):
        print(f"{idx}. Matrícula: {est.get('matricula')} | Nombre: {est.get('nombre')} | Carrera: {est.get('carrera')} | Edad: {est.get('edad')}")

def actualizar_estudiante(coleccion):
    print("\n--- 4. ACTUALIZAR ESTUDIANTE ---")
    matricula = input("Ingresa la matrícula a modificar: ")
    estudiante = coleccion.find_one({"matricula": matricula})

    if not estudiante:
        print(" Estudiante no encontrado.")
        return

    print("Ingresa los nuevos datos (presiona Enter para mantener el valor actual):")
    nuevo_nombre = input(f"Nuevo Nombre [{estudiante.get('nombre')}]: ")
    nueva_carrera = input(f"Nueva Carrera [{estudiante.get('carrera')}]: ")
    nueva_edad = input(f"Nueva Edad [{estudiante.get('edad')}]: ")

    cambios = {}
    if nuevo_nombre.strip():
        cambios["nombre"] = nuevo_nombre
    if nueva_carrera.strip():
        cambios["carrera"] = nueva_carrera
    if nueva_edad.strip():
        try:
            cambios["edad"] = int(nueva_edad)
        except ValueError:
            print("Edad inválida, se mantendrá la anterior.")

    if cambios:
        coleccion.update_one({"matricula": matricula}, {"$set": cambios})
        print(" Registro actualizado correctamente.")
    else:
        print("No se realizaron cambios.")

def eliminar_estudiante(coleccion):
    print("\n--- 5. ELIMINAR ESTUDIANTE ---")
    matricula = input("Ingresa la matrícula a borrar: ")
    resultado = coleccion.delete_one({"matricula": matricula})

    if resultado.deleted_count > 0:
        print(" Estudiante eliminado con éxito.")
    else:
        print(" No se encontró a nadie con esa matrícula.")

def menu():
    coleccion = conectar()

    while True:
        print("\n=================================")
        print("   GESTOR DE ESTUDIANTES (CRUD)")
        print("=================================")
        print("1. Agregar estudiante (Create)")
        print("2. Buscar un estudiante (Read)")
        print("3. Ver todos los estudiantes (Read All)")
        print("4. Actualizar estudiante (Update)")
        print("5. Eliminar estudiante (Delete)")
        print("6. Salir")

        opcion = input("Elige una opción (1-6): ").strip()

        if opcion == "1":
            crear_estudiante(coleccion)
        elif opcion == "2":
            consultar_un_estudiante(coleccion)
        elif opcion == "3":
            consultar_todos(coleccion)
        elif opcion == "4":
            actualizar_estudiante(coleccion)
        elif opcion == "5":
            eliminar_estudiante(coleccion)
        elif opcion == "6":
            print("¡Programa finalizado!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
EOF