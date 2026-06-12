# Clase padre original
class Carro:
    def __init__(self, modelo, color, numero_puertas, capacidad_pasajeros):
        self.modelo = modelo
        self.color = color
        self.numero_puertas = numero_puertas
        self.capacidad_pasajeros = capacidad_pasajeros

    # metodos
    def arranque(self):
        return "El vehiculo ha arrancado"

    def apagado(self):
        return "El vehiculo se ha apagado"

    def aceleracion_frenado(self):
        return "El vehiculo acelera y frena correctamente"

    def direccion(self):
        return "Sistema de direccion funcionando"

    def climatizacion(self):
        return "Climatizacion por aire"

    # Metodos que se sobrescriben
    def tipo_seguridad(self):
        return "Seguridad basica"

    def luces(self):
        return "Luces basicas"

    def ventanas(self):
        return "Sistema de ventanas basicas"

    def espejos(self):
        return "Espejos basicas"

    def ver_info(self):
        print("---- INFORMACION ----")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Puertas: {self.numero_puertas}")
        print(f"Pasajeros: {self.capacidad_pasajeros}")


# Carro Deportivo
class Carro_Deportivo(Carro):

    def tipo_seguridad(self):
        return "Seguridad alta"

    def luces(self):
        return "Luces modernas"

    def ventanas(self):
        return "No tiene ventanas"

    def espejos(self):
        return "Espejos básicos"