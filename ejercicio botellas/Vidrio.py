# Cargamos el archivo plastico.
PlasticoModule = __import__("Plastico")
Botella = PlasticoModule.Botella
# Clase hija: Vidrio
class Vidrio(Botella):
    def __init__(self, material, forma, capacidad, diseño, tapa, grabados, transparencia):
        super().__init__(material, forma, capacidad, diseño, tapa, grabados)
        self.transparencia = transparencia

    def ver_info(self):
        super().ver_info()
        print(f"Transparencia: {self.transparencia}")