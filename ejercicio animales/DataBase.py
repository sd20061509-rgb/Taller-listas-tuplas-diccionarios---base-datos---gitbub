class BaseDatos:
    def __init__(self):
        self.lista_animales = []

    # Agregar
    def insertar(self, animal):
        self.lista_animales.append(animal)
        print("Animal guardado en la base de datos.")

    # Ver posicion
    def buscar(self, indice):
        if 0 <= indice < len(self.lista_animales):
            return self.lista_animales[indice]
        return None

    # Actualizar
    def actualizar(self, indice, nueva_edad):
        animal = self.buscar(indice)
        if animal:
            animal.edad = nueva_edad
            print("Edad del animal actualizada.")

    # Eliminar
    def eliminar(self, indice):
        if 0 <= indice < len(self.lista_animales):
            self.lista_animales.pop(indice)
            print("Animal eliminado de la base de datos.")

    # Reporte general
    def imprimir_reporte(self):
        print("\n=== REPORTE DE LA BASE DE DATOS ===")
        for i in range(len(self.lista_animales)):
            print(f"\nPosicion en BD: {i}")
            self.lista_animales[i].ver_info()