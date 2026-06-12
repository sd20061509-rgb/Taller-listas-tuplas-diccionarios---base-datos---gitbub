class BaseDatos:
    def __init__(self):
        self.lista_vehiculos = []

    # Agregar
    def insertar(self, vehiculo):
        self.lista_vehiculos.append(vehiculo)
        print("Vehiculo guardado .")

    # Ver posicion 
    def buscar(self, indice):
        if 0 <= indice < len(self.lista_vehiculos):
            return self.lista_vehiculos[indice]
        return None

    # Actualizar 
    def actualizar(self, indice, nuevo_color):
        vehiculo = self.buscar(indice)
        if vehiculo:
            vehiculo.color = nuevo_color
            print("Color del vehiculo actualizado.")

    # Eliminar 
    def eliminar(self, indice):
        if 0 <= indice < len(self.lista_vehiculos):
            self.lista_vehiculos.pop(indice)
            print("Vehiculo eliminado de la base de datos.")

    # imprimir reporte 
    def imprimir_reporte(self):
        print("\n=== REPORTE DE LA BASE DE DATOS ===")
        for i in range(len(self.lista_vehiculos)):
            print(f"\nPosicion en BD: {i}")
            self.lista_vehiculos[i].ver_info()