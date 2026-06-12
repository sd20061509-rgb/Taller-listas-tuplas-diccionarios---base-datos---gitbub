# --- CLASE PADRE: ANIMAL ---
class Animal:
    def __init__(self, nombre, edad, habitat, dieta, tamano, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamano = tamano
        self.color = color

    # Metodos
    def reproduction(self):
        return "Tipo de reproduccion: Sexual (comun en todas estas especies)."

    def alimentarse(self):
        return f"{self.nombre} es {self.dieta} y esta buscando comida."

    def instintos(self):
        return "Instinto: Sobrevivir ante el entorno y depredadores."

    def descanso(self):
        return "Estado: Descansando (recuperando energia)."

    def ver_info(self):
        print(f"\n=== FICHA: {self.nombre.upper()} ===")
        print(f"Atributos , Edad: {self.edad}")
        print(f"Atributos , Habitat: {self.habitat}")
        print(f"Atributos , Dieta: {self.dieta}")
        print(f"Atributos , Tamaño: {self.tamano}")
        print(f"Atributos , Color: {self.color}")


# --- CLASE HIJA 1 ---
class Caballo(Animal):
    def moverse(self): return "Movimiento: se mueve velozmente por la pradera."
    def comunicación(self): return "Comunicacion: chilla para llamar a otros caballos."
    def adaptacion(self): return "Adaptacion: Posee pezuñas para correr largas distancias."
    def sueno(self): return "Sueño: Duerme unas 3 horas al dia."
    def interaccion_social(self): return "Social: Vive en manadas jerarquicas."