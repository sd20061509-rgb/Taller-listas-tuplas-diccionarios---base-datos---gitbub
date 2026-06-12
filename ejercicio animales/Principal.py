from DataBase import BaseDatos
from Caballo import Caballo
from Cocodrilo import Cocodrilo
from Pez import Pez
from Escarabajo import Escarabajo
from Pato import Pato


db = BaseDatos()

# ----CODIGO PRINCIPAL----

# Instanciamos los animales con sus respectivos datos.
el_caballo = Caballo("indomable", 7, "Pradera", "Herbivoro", "Grande", "Negro")
el_cocodrilo = Cocodrilo("Jacala", 12, "Rio", "Carnivoro", "Grande", "Verde")
el_pez = Pez("golflish", 1, "Arrecife", "Herbivoro", "Pequeño", "Rayado")
el_insecto = Escarabajo("atlas", 1, "Selva", "Herbivoro", "Pequeño", "Marron")
el_pato = Pato("Mac Pato", 3, "Lago", "Herbivoro", "Mediano", "Blanco")

# Agregar a la base de datos
db.insertar(el_caballo)
db.insertar(el_cocodrilo)
db.insertar(el_pez)
db.insertar(el_insecto)
db.insertar(el_pato)

# --- PRUEBA DEL REPORTE ---
print("\n=== REPORTE GENERAL INICIAL ===")
for i in range(len(db.lista_animales)):
    animal = db.buscar(i)
    if animal:
        animal.ver_info()
        print(animal.moverse())
        print(animal.comunicación())
        print(animal.reproduction())
        print(animal.alimentarse())
        print(animal.sueno())
        print(animal.interaccion_social())

# --- Cambiamos la edad del pez en posicion 2 ---
print("\n>>> Actualizando edad del Pez...")
db.actualizar(2, 2)

# --- Sacamos al cocodrilo en posicion 1 ---
print("\n>>> Eliminando Cocodrilo de la BD...")
db.eliminar(1)

# Ver reporte final .
db.imprimir_reporte()