ventas = []

for i in range(7):
    venta = float(input("Ingresa la venta del dia: "))
    ventas.append(venta)

total = sum(ventas)
promedio = total / 7

mayor = max(ventas)

dias = 0

for venta in ventas:
    if venta > 5000:
        dias += 1

print("\n--- RESULTADOS DE VENTAS ---")
print("Ventas registradas:", ventas)
print("Venta total: $", total)
print("Promedio diario: $", promedio)
print("Mayor venta: $", mayor)
print("Dias con ventas mayores a $5000:", dias)

