# Definición de la clase que representa el objeto del mundo real
class Automovil:
    # Constructor: Define los 3 atributos principales del objeto
    def __init__(self, marca, modelo, color):
        self.marca = marca        # Atributo 1
        self.modelo = modelo      # Atributo 2
        self.color = color        # Atributo 3
        self.encendido = False    # Atributo extra para control del estado

    # Método 1: Mostrar la información del vehículo
    def mostrar_informacion(self):
        print(f"Automóvil: {self.marca} {self.modelo} | Color: {self.color}")

    # Método 2: Simular la acción de encender el vehículo
    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} ha sido encendido. ¡Rum-rum!")
        else:
            print(f"El {self.marca} {self.modelo} ya está encendido.")


# CREACIÓN Y USO DE OBJETOS 

# Creación del Objeto 1
print("--- Instanciando el Objeto 1 ---")
auto_personal = Automovil("Toyota", "Corolla", "Rojo")
auto_personal.mostrar_informacion()  # Llamada al método 1
auto_personal.encender()             # Llamada al método 2

print("\n--- Instanciando el Objeto 2 ---")
# Creación del Objeto 2 (Diferente al primero)
auto_trabajo = Automovil("Chevrolet", "Sail", "Blanco")
auto_trabajo.mostrar_informacion()   # Llamada al método 1
auto_trabajo.encender()              # Llamada al método 2