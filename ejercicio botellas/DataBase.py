class BaseDatos:
    def __init__(self):
        self.lista_botellas = []

    # Agregar
    def insertar(self, botella):
        self.lista_botellas.append(botella)
        print("Botella agregada a la base de datos .")

    # Ver una sola por su posicion en la lista.
    def buscar(self, indice):
        if 0 <= indice < len(self.lista_botellas):
            return self.lista_botellas[indice]
        return None

    # Actualizar usando tu set_capacidad del objeto botella.
    def actualizar(self, indice, nueva_capacidad):
        botella = self.buscar(indice)
        if botella:
            botella.set_capacidad(nueva_capacidad)
            print("Capacidad de la botella actualizada .")

    # Eliminar de la lista.
    def eliminar(self, indice):
        if 0 <= indice < len(self.lista_botellas):
            self.lista_botellas.pop(indice)
            print("Botella eliminada de la base de datos.")

    # impresion de datos .
    def imprimir_reporte(self):
        print("\n=== BASE DE DATOS ===")
        for i in range(len(self.lista_botellas)):
            print(f"\nPosicion en BD: {i}")
            # Llama directamente al metodo original ver_info
            self.lista_botellas[i].ver_info()