CaballoModule = __import__("Caballo")
Animal = CaballoModule.Animal

# --- CLASE HIJA 2 ---
class Cocodrilo(Animal):
    def moverse(self): return "Movimiento: lenta en tierra y nada con potencia en el agua."
    def comunicación(self): return "Comunicacion: Emite gruñidos y vibraciones."
    def adaptacion(self): return "Adaptacion: Camuflaje acuatico y piel extremadamente dura."
    def sueno(self): return "Sueño: Duerme unas 17 horas al dia."
    def interaccion_social(self): return "Social: Es un animal solitario y territorial."