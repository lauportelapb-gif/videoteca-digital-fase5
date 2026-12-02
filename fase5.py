
# PROBLEMA 4 - VIDEOTECA DIGITAL
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante - Laura Sofia Portela Pabón 

# 1. Matriz con la información de las películas
peliculas = [
    ["Interestelar", 2014, 9.0, "Ciencia ficción"],
    ["Titanic", 1997, 9.2, "Romance"],
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Coco", 2017, 9.0, "Animación"],
    ["Gladiator", 2000, 8.5, "Acción"],
    ["Avatar", 2009, 8.7, "Ciencia ficción"],
    ["Up", 2009, 8.6, "Animación"]
]

# 2. Función para contar las películas que cumplen los criterios
def contar_peliculas(matriz, calificacion_minima, anio_minimo):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion_minima and pelicula[1] >= anio_minimo:
            contador += 1

    return contador


# 3. Definir los criterios de búsqueda
calificacion_minima = 8.5
anio_minimo = 2000

# 4. Llamar a la función
total = contar_peliculas(
    peliculas,
    calificacion_minima,
    anio_minimo
)

# 5. Mostrar el resultado
print("===================================")
print("          VIDEOTECA DIGITAL")
print("===================================")
print("Calificación mínima:", calificacion_minima)
print("Año mínimo:", anio_minimo)
print("-----------------------------------")
print("Total de películas que cumplen:", total)
print("===================================")


