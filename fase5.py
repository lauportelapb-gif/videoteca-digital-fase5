# matriz 
peliculas = [
    ["Interestelar", 2014, 9.0, "Ciencia ficción"],  
    ["Titanic", 1997, 9.2, "Romance"],
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Coco", 2017, 9.0, "Animación"],  
    ["Gladiator", 2000, 8.5, "Acción"],
    ["Avatar", 2009, 8.7, "Ciencia ficción"],
    ["Up", 2009, 8.6, "Animación"]  
]
calificacion_minima = 8.5
anio_minimo = 2000
  
contador = 0

for pelicula in peliculas:
    if pelicula[2] >= calificacion_minima and pelicula[1] >= anio_minimo:
        print(pelicula[0])  # Imprime el título de cada película
        contador += 1

print(f"Total de películas: {contador}")

def contar_peliculas(matriz, calificacion_minima,anio_minimo): 
      contador = 0

      for pelicula in matriz:
            if pelicula[2] >= calificacion_minima and pelicula[1] >= anio_minimo:
                contador += 1

      return contador

# llamar la función y mostrar el resultado
calificacion_minima = 8.5
anio_minimo = 2000

total = contar_peliculas(peliculas, calificacion_minima, anio_minimo)

print("Total de películas:", total)

