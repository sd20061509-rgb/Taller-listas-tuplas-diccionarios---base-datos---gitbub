CaballoModule = __import__("Caballo")
Animal = CaballoModule.Animal

# --- CLASE HIJA 4 ---
class Pato(Animal):
    def moverse(self): return "Movimiento: Camina o nada con sus patas palmeadas y vuela."
    def comunicación(self): return "Comunicacion: Se comunica con chillidos."
    def adaptacion(self): return "Adaptacion: Plumas impermeables para nadar."
    def sueno(self): return "Sueño: Duerme unas 10 horas al dia."
    def interaccion_social(self): return "Social: Muy sociable, vive en grupos numerosos."