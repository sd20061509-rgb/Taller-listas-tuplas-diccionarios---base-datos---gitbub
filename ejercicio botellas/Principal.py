
from DataBase import BaseDatos
from Plastico import Plastico  
from Vidrio import Vidrio 
from Aluminio import Aluminio 

db = BaseDatos()

# ----  CODIGO PRINCIPAL  ----

print("=== BOTELLA DE VIDRIO ===")
botella_vidrio = Vidrio("Vidrio", "Alargada", "900ml", "Liso", "Corcho", "No", "media")
print(botella_vidrio.cierre_hermetico())
print(botella_vidrio.comprobar_transparencia())
print(f"Nivel de transparencia: {botella_vidrio.transparencia}")

# Guardamos en la base de datos .
db.insertar(botella_vidrio)


print("\n=== BOTELLA DE PLASTICO ===")
botella_plastico = Plastico("Plastico", "Cilindrica", "500ml", "Ergonomica", "Rosca", "Logo", "Si","alta")
botella_plastico.set_capacidad("1 Litro") 
print(botella_plastico.aplicar_reutilizacion())
print(botella_plastico.comprobar_transparencia())
print(f"Nivel de transparencia: {botella_plastico.transparencia}")

# Guardamos en la base de datos .
db.insertar(botella_plastico)


print("\n=== BOTELLA DE ALUMINIO ===")
botella_Aluminio = Aluminio("Aluminio", "Deportiva", "750ml", "Pavonado", "Rosca", "No", "Si")
# Guardamos la tercera en la base de datos .
db.insertar(botella_Aluminio)


# --- Imprimir reporte ---
db.imprimir_reporte()

# --- Actualizar botella ---
print("\n>>> Actualizando botella de plastico (posicion 1)...")
db.actualizar(1, "2 Litros")

# --- Eliminar botella ---
print("\n>>> Eliminando botella de vidrio (posicion 0)...")
db.eliminar(0)

# Ver cómo quedo la base de datos .
db.imprimir_reporte()