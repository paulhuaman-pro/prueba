numeros_positivos = []
    
while True:
    try:
        numero = float(input("Ingresa número (Negativo para terminar): "))
    except ValueError:
        continue
            
    if numero < 0:
        break
        
    numeros_positivos.append(numero)

print("--- Resultado ---")
if numeros_positivos:
    suma_total = sum(numeros_positivos)
    cantidad_numeros = len(numeros_positivos)
    promedio = suma_total / cantidad_numeros 
    print(f"Promedio: {promedio:.2f}")
else:
    print("No se ingresaron números positivos.")