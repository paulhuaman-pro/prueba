numeros_ingresados = []
numero = None 
    
while numero != 0:
    try:
        numero = float(input("Ingresa número (0 para terminar): "))
            
        if numero != 0:
            numeros_ingresados.append(numero)
            
    except ValueError:
        pass

print("--- Resultado ---")
if numeros_ingresados:
    suma_total = sum(numeros_ingresados)
    print(f"Suma total: {suma_total:.2f}")
else:
    print("No se ingresaron números para sumar.")