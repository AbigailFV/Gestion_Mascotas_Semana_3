
# Sistema de gestión de mascotas
# Programa 2: Programación Orientada a Objetos

# Clase que representa una mascota
class Mascota:

    # Constructor para inicializar los atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información de la mascota
    def mostrar_informacion(self):
        print("\n--- INFORMACIÓN DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Método para representar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print("Sonido: ¡Guau, guau!")
        elif self.especie.lower() == "gato":
            print("Sonido: ¡Miau, miau!")
        else:
            print("Sonido: No especificado.")
