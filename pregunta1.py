asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
aprobadas = []

for asig in list(asignaturas): 
    try:
        nota = float(input(f"Nota de {asig}: "))
        if nota >= 13:
         aprobadas.append(asig)
    except ValueError:
        pass

for asig in aprobadas:
    asignaturas.remove(asig)
            
if asignaturas:
    print("Tienes que repetir:", asignaturas)
else:
    print("¡Todo aprobado!")