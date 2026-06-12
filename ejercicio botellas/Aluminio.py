# Cargamos el archivo vecino usando su nombre exacto (sensible a mayúsculas)
PlasticoModule = __import__("Plastico")
Botella = PlasticoModule.Botella

# Clase hija: Aluminio
class Aluminio(Botella):
    def __init__(self, material, forma, capacidad, diseño, tapa, grabados, es_termica):
        super().__init__(material, forma, capacidad, diseño, tapa, grabados)
        self.es_termica = es_termica

    def ver_info(self):
        super().ver_info()
        print(f"Es térmica: {self.es_termica}")