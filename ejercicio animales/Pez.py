CaballoModule = __import__("Caballo")
Animal = CaballoModule.Animal

# --- CLASE HIJA 5 ---
class Pez(Animal):
    def moverse(self): return "Movimiento: Se desplaza nadando mediante aletas y cola."
    def comunicación(self): return "Comunicacion: Usa movimientos corporales."
    def adaptacion(self): return "Adaptacion: Tiene branquias para respirar bajo el agua."
    def sueno(self): return "Sueño: Duerme entre 7 y 9 horas."
    def interaccion_social(self): return "Social: Suele nadar en bancos para protegerse."