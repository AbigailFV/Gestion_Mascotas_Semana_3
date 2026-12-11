
# Sistema de gestión de mascotas
# Programa 1: Programación Tradicional

# Función para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


# Función para mostrar la información registrada
def mostrar_informacion(nombre, especie, edad):
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Ejecución del programa principal
print("=== SISTEMA DE GESTIÓN DE MASCOTAS ===")
print("Programación Tradicional\n")

nombre, especie, edad = registrar_mascota()

mostrar_informacion(nombre, especie, edad)
