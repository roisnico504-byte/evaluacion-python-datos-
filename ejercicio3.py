temperaturas = []
frios = 0
normales = 0

for i in range(10):
    temperatura = float(input("Ingresa la temperatura: "))
    temperaturas.append(temperatura)

print("\n--- REGISTRO DE TEMPERATURAS ---")

for temperatura in temperaturas:
    print("Temperatura:", temperatura, "°C")

    if temperatura < 15:
        print("Estado: Frio")
        frios += 1

    elif temperatura <= 30:
        print("Estado: Normal")
        normales += 1

    else:
        print("Estado: Calor extremo")
        calor += 1


promedio = sum(temperaturas) / 10
maxima = max(temperaturas)
minima = min(temperaturas)


print("\n--- RESULTADOS CLIMATICOS ---")
print("Temperatura promedio:", promedio, "°C")
print("Temperatura maxima:", maxima, "°C")
print("Temperatura minima:", minima, "°C")
print("Dias frios:", frios)
print("Dias normales:", normales)
print("Dias de calor extremo:", calor)

