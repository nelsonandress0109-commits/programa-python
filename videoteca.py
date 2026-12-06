# Videoteca Digital - Problema 4

# Matriz: [Titulo, Año, Calificacion, Genero]
videoteca = [
    ["Avengers", 2012, 8.5, "Accion"],
    ["Interstellar", 2014, 9.0, "Ciencia Ficcion"],
    ["Coco", 2017, 8.8, "Animacion"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Parasite", 2019, 8.5, "Drama"],
    ["Dune", 2021, 8.0, "Ciencia Ficcion"],
    ["Avatar 2", 2022, 7.6, "Accion"]
]

# Funcion que cuenta los titulos que cumplen los 2 criterios
def contar_titulos(matriz, umbral, anio_limite):
    contador = 0
    for titulo in matriz:
        calificacion = titulo[2]
        anio = titulo[1]
        # Condicion simultanea con AND
        if calificacion >= umbral and anio >= anio_limite:
            print(f"{titulo[0]} - Año: {anio} - Calificacion: {calificacion} - Genero: {titulo[3]}")
            contador = contador + 1
    return contador

# Programa principal
umbral = float(input("Ingrese el umbral de calificacion: "))
anio_limite = int(input("Ingrese el año limite: "))

print("\nTitulos que cumplen la condicion:")
print("----------------------------------")
total = contar_titulos(videoteca, umbral, anio_limite)
print("----------------------------------")
print(f"Total de titulos que cumplen: {total}")