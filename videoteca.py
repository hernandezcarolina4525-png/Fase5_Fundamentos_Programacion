
# PROGRAMA: VIDEOTECA DIGITAL

# Matriz con la informacion de las peliculas
# [Titulo, Año de lanzamiento, Calificacion, Genero]

videoteca = [
    ["Avatar", 2022, 9, "Ciencia ficcion"],
    ["Titanic", 1997, 8, "Romance"],
    ["Intensamente 2", 2024, 9, "Animacion"],
    ["Interestelar", 2014, 10, "Ciencia ficcion"],
    ["Super Mario Bros", 2023, 8, "Animacion"],
    ["Coco", 2017, 9, "Aventura"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Barbie", 2023, 7, "Comedia"]
]


# Funcion para contar los titulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    for titulo in matriz:
        if titulo[2] >= calificacion_minima and titulo[1] >= anio_limite:
            contador = contador + 1

    return contador


# Criterios establecidos
calificacion_minima = 8
anio_limite = 2020

# Llamar a la funcion
total = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

# Mostrar el resultado
print("===== VIDEOTECA DIGITAL =====")
print("Calificacion minima:", calificacion_minima)
print("Año limite:", anio_limite)
print("Total de titulos que cumplen ambos criterios:", total)
