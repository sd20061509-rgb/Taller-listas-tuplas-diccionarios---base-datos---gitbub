PlasticoModule = __import__("Carro_Deportivo")
Carro = PlasticoModule.Carro

# Van
class Van(Carro):

    def tipo_seguridad(self):
        return "Seguridad basica"

    def luces(self):
        return "Luces basicas"

    def ventanas(self):
        return "Tiene ventanas"

    def mirrors(self):
        return "Espejos basicos"