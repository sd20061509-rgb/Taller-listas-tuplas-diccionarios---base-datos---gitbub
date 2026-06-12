# 1.clase botella hijas plastico.
class Botella :
    def __init__(self,material,forma,capacidad,diseño,tapa,grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseño = diseño
        self.tapa = tapa
        self.grabados = grabados

    # material
    def get_material(self):
        return self.material
    def set_material(self,nuevo_material):
        self.material=nuevo_material

    # capacidad
    def get_capacidad(self):
        return self.capacidad
    def set_capacidad(self,nueva_capacidad):
        self.capacidad=nueva_capacidad

    # metodos originales
    def contener_liquido(self):
        return f"La botella de {self.material} esta llena."

    def facilitar_el_vertido(self):
        return "se ha facilitado el vertido."

    def cierre_hermetico(self):
        return "Botella sellada ."

    def transporte(self):
        return "se ha trasportado correctamente."

    def manejo(self):
        return "se ha manejado correctamente ."

    def compatibility(self):
        return " ha sido compatible con Bebidas Calientes / Frías ."

    def aplicar_reutilizacion(self):
        return "la botella se ha reutilizado."

    def comprobar_transparencia(self):
        return "la botella es transparente."

    def ver_info(self):
        print("---- INFORMACIÓN ----")
        print(f"Material: {self.material}")
        print(f"Forma: {self.forma}")
        print(f"Capacidad: {self.capacidad}")
        print(f"Diseño: {self.diseño}")
        print(f"Tapa: {self.tapa}")
        print(f"Grabados: {self.grabados}")


# Clase hija: Plastico
class Plastico(Botella):
    def __init__(self, material, forma, capacidad, diseño, tapa, grabados, reutilizable, transparencia):
        super().__init__(material, forma, capacidad, diseño, tapa, grabados)
        self.reutilizable = reutilizable
        self.transparencia = transparencia
        
    def ver_info(self):
        super().ver_info()
        print(f"Reutilizable: {self.reutilizable}")