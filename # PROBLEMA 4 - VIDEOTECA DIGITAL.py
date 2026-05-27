# ============================================
# PROBLEMA 4 - VIDEOTECA DIGITAL
# ============================================
# Programa realizado en Python
# Objetivo:
# Contar los títulos audiovisuales que tengan:
# 1. Calificación mayor o igual a un valor dado
# 2. Año de lanzamiento posterior o igual a un año límite
# ============================================


# MATRIZ DE DATOS
# [Título, Año, Calificación, Género]

videoteca = [
    ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
    ["Avatar", 2009, 8.2, "Acción"],
    ["Spider-Man: No Way Home", 2021, 8.7, "Superhéroes"],
    ["Encanto", 2021, 7.9, "Animación"],
    ["Top Gun: Maverick", 2022, 8.8, "Acción"],
    ["The Batman", 2022, 8.1, "Suspenso"],
    ["Duna", 2021, 8.4, "Ciencia Ficción"]
]


# ============================================
# MÓDULO PARA CONTAR TÍTULOS POPULARES
# ============================================

def contar_titulos_populares(matriz, calificacion_minima, anio_limite):

    contador = 0

    for titulo in matriz:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        # Verificar condiciones
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador



# PROGRAMA PRINCIPAL


print("===================================")
print("       VIDEOTECA DIGITAL")
print("===================================")



# VALIDACIÓN DE CALIFICACIÓN


while True:

    try:

        calificacion_minima = float(
            input("Ingrese la calificación mínima (1 - 10): ")
        )

        # Validar rango
        if calificacion_minima >= 1 and calificacion_minima <= 10:
            break

        else:
            print("ERROR: La calificación debe estar entre 1 y 10.")

    except ValueError:
        print("ERROR: Debe ingresar un número válido.")



# VALIDACIÓN DEL AÑO


while True:

    try:

        anio_limite = int(
            input("Ingrese el año límite (4 cifras): ")
        )

        # Validar que tenga 4 cifras
        if anio_limite >= 1000 and anio_limite <= 9999:
            break

        else:
            print("ERROR: El año debe tener 4 cifras.")

    except ValueError:
        print("ERROR: Debe ingresar un año válido.")



# LLAMADO AL MÓDULO


resultado = contar_titulos_populares(
    videoteca,
    calificacion_minima,
    anio_limite
)



# MOSTRAR RESULTADOS


print("\n===================================")
print("     RESULTADO DE LA BÚSQUEDA")
print("===================================")

print("Cantidad de títulos encontrados:", resultado)



# MOSTRAR TÍTULOS QUE CUMPLEN


print("\nTÍTULOS QUE CUMPLEN LOS CRITERIOS:\n")

encontrado = False

for titulo in videoteca:

    nombre = titulo[0]
    anio = titulo[1]
    calificacion = titulo[2]
    genero = titulo[3]

    if calificacion >= calificacion_minima and anio >= anio_limite:

        encontrado = True

        print("-----------------------------------")
        print("Título:", nombre)
        print("Año:", anio)
        print("Calificación:", calificacion)
        print("Género:", genero)


# VALIDAR SI NO HAY RESULTADOS


if encontrado == False:

    print("No se encontraron títulos con esos criterios.")


print("\n===================================")
print("        FIN DEL PROGRAMA")
print("===================================")