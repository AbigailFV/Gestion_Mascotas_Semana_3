
# Importación de la clase Mascota
from mascota import Mascota

# Encabezado del programa
print("=== SISTEMA DE GESTIÓN DE MASCOTAS ===")
print("Programación Orientada a Objetos")

# Creación de dos objetos de la clase Mascota
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Mostrar información y sonido de la primera mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostrar información y sonido de la segunda mascota
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
