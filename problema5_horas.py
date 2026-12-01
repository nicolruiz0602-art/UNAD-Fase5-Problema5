
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 5: HORAS TRABAJADAS Y CLASIFICACION DE JORNADA

# Funcion para calcular las horas semanales
def calcular_jornada(recurso):

    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Matriz con los cuatro recursos
# Cada fila contiene nombre y horas de lunes a viernes

recursos = [
    ["Ana Torres", 8, 8, 8, 8, 8],
    ["Luis Perez", 9, 9, 8, 9, 8],
    ["Maria Gomez", 7, 8, 8, 7, 8],
    ["Carlos Ruiz", 10, 9, 9, 8, 8]
]


# Mostrar el reporte semanal

print("REPORTE SEMANAL DE HORAS TRABAJADAS")
print("-" * 62)

print(f'{"Nombre del recurso":<20} {"Total de horas":<16} Clasificacion')

print("-" * 62)

# Recorrer la matriz y calcular las horas

for recurso in recursos:

    total, clasificacion = calcular_jornada(recurso)

    print(f"{recurso[0]:<20} {total:<16} {clasificacion}")

print("-" * 62)
