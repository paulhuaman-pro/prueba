estudiantes = ["Ana", "Beto", "Carlos", "Diana"]
ausentes = []
presentes = 0
    
for nombre in estudiantes:
    while True:
        asistencia = input(f"¿{nombre}? (P/A): ").strip().upper()
        if asistencia in ('P', 'A'):
            break
        print("Inválido.")

    if asistencia == 'P':
        presentes += 1
    else:
        ausentes.append(nombre)

print("--- Resumen ---")
print(f"Presentes: {presentes}")
print(f"Ausentes: {ausentes}")