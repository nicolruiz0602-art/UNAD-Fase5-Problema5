
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 5: REGISTRO INTERACTIVO DE HORAS SEMANALES

# Funcion para calcular y clasificar la jornada
def calcular_jornada(recurso):

    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Funcion para solicitar y validar las horas diarias
def solicitar_horas(dia):

    while True:
        try:
            horas = float(input(f"Ingrese las horas del {dia}: "))

            if horas < 0:
                print("Error: las horas no pueden ser negativas.")
            else:
                return horas

        except ValueError:
            print("Error: debe ingresar un valor numerico.")


# Matriz que almacenara los cuatro recursos
recursos = []

dias = ["lunes", "martes", "miercoles", "jueves", "viernes"]


# Registro de informacion de los cuatro recursos
print("REGISTRO SEMANAL DE HORAS TRABAJADAS")
print("-" * 50)

for numero in range(4):

    print(f"\nREGISTRO DEL RECURSO {numero + 1}")

    nombre = input("Ingrese el nombre del recurso: ").strip()

    while nombre == "":
        print("El nombre no puede estar vacio.")
        nombre = input("Ingrese el nombre del recurso: ").strip()

    recurso = [nombre]

    for dia in dias:
        horas = solicitar_horas(dia)
        recurso.append(horas)

    recursos.append(recurso)


# Mostrar el reporte semanal
print("\nREPORTE SEMANAL DE HORAS TRABAJADAS")
print("-" * 65)

print(f'{"Nombre del recurso":<22} {"Total de horas":<18} Clasificacion')

print("-" * 65)

for recurso in recursos:

    total, clasificacion = calcular_jornada(recurso)

    print(f"{recurso[0]:<22} {total:<18.2f} {clasificacion}")

print("-" * 65)
