PlasticoModule = __import__("Carro_Deportivo")
Carro = PlasticoModule.Carro

# Camion de carga
class Camion_Carga(Carro):

    def tipo_seguridad(self):
        return "Seguridad basica"

    def luces(self):
        return "Luces basicas"

    def ventanas(self):
        return "Tiene ventanas"

    def espejos(self):
        return "Espejos aumentados"