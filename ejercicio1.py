cantidad = int(input("cantidad de estudiantes: "))

suma = 0
aprobados = 0
reprobados = 0

mayor = 0
menor = 100

for i in range(cantidad):
    calificacion = float(input("Ingresa la calificacion: "))
    suma += calificacion

    if calificacion > mayor:
        mayor = calificacion

    if calificacion < menor:
        menor = calificacion

    if calificacion >= 60:
        aprobados += 1
    else:
        reprobados += 1

promedio = suma / cantidad

print("\n--- RESULTADOS ---")
print("Promedio del grupo:", promedio)
print("Calificacion mas alta:", mayor)
print("Calificacion mas baja:", menor)
print("Aprobados:", aprobados)
print("Reprobados:", reprobados)
