CaballoModule = __import__("Caballo")
Animal = CaballoModule.Animal

# --- CLASE HIJA 3 ---
class Escarabajo(Animal):
    def moverse(self): return "Movimiento: Camina sobre seis patas y puede volar."
    def comunicación(self): return "Comunicacion: Usa feromonas y sonidos por sus patas."
    def adaptacion(self): return "Adaptacion: Exoesqueleto resistente y cuernos de defensa."
    def sueno(self): return "Sueño: Duerme periodos cortos de 4 a 5 horas."
    def interaccion_social(self): return "Social: Es mayormente solitario."