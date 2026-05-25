# Matriz con nombre y horas trabajadas

empleados = [
    ["Juan", 8, 8, 9, 8, 10],
    ["Ana", 7, 8, 8, 8, 7],
    ["Carlos", 9, 9, 8, 9, 9],
    ["Laura", 8, 8, 8, 8, 8]
]
# Función para calcular horas y clasificación

def calcular_horas(horas):
    
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion
# Recorrer la matriz de empleados
# Recorrer la matriz de empleados

for empleado in empleados:

    nombre = empleado[0]

    horas = empleado[1:]

    total, clasificacion = calcular_horas(horas)

    print("\n================================")
    print("REPORTE DE HORAS TRABAJADAS")
    print("================================")
    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)