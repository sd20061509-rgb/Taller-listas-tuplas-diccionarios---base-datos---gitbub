from DataBase import BaseDatos
from Carro_Deportivo import Carro_Deportivo
from Van import Van
from Camion_Carga import Camion_Carga

db = BaseDatos()

# ----  CODIGO PRINCIPAL  ----

print("=== CARRO DEPORTIVO ===")
deportivo = Carro_Deportivo("Ferrari", "Rojo", 2, 2)
deportivo.ver_info()
print(deportivo.arranque())
print(deportivo.tipo_seguridad())
print(deportivo.luces())
print(deportivo.ventanas())
print(deportivo.espejos())

# Agregar a la base de datos
db.insertar(deportivo)


print("\n=== VAN ===")
van = Van("Toyota", "Blanco", 4, 12)
van.ver_info()
print(van.tipo_seguridad())
print(van.luces())
print(van.ventanas())

# Agregar a la base de datos
db.insertar(van)


print("\n=== CAMION DE CARGA ===")
camion = Camion_Carga("Volvo", "Azul", 2, 3)
camion.ver_info()
print(camion.tipo_seguridad())
print(camion.luces())
print(camion.ventanas())
print(camion.espejos())

# Agregar a la base de datos
db.insertar(camion)


# --- PRUEBA DEL REPORTE  ---
db.imprimir_reporte()

# --- Cambiamos color a la Van en posicion 1 ---
print("\n>>> Actualizando color de la Van...")
db.actualizar(1, "Gris Plata")

# --- Sacamos al Ferrari en posicion 0---
print("\n>>> Eliminando Deportivo de la BD...")
db.eliminar(0)

# Ver reporte final 
db.imprimir_reporte()