# ==========================================================
# Fundamentos de Programación - 213022
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital
# Cuenta cuántos títulos tienen buena calificación Y son recientes
# ==========================================================

# ---------- Datos iniciales (matriz) ----------
# Formato de cada fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["El Origen", 2010, 9, "Ciencia ficción"],
    ["Coco", 2017, 9, "Animación"],
    ["Parásitos", 2019, 8, "Drama"],
    ["Titanic", 1997, 8, "Romance"],
    ["Spider-Man: Un nuevo universo", 2018, 8, "Animación"],
    ["Encanto", 2021, 7, "Animación"],
    ["Joker", 2019, 6, "Drama"],
    ["Oppenheimer", 2023, 9, "Drama"],
]

# ---------- Criterios (constantes) ----------
UMBRAL_CALIFICACION = 8   # calificación mínima aceptada
ANIO_LIMITE = 2018        # año mínimo de lanzamiento


# ---------- Procedimiento: muestra el catálogo ----------
def mostrar_catalogo(matriz):
    print("CATÁLOGO DE LA VIDEOTECA")
    print("-" * 60)
    for fila in matriz:
        titulo = fila[0]
        anio = fila[1]
        calificacion = fila[2]
        genero = fila[3]
        print(f"{titulo:<32} {anio}   {calificacion:>2}/10   {genero}")
    print("-" * 60)


# ---------- Función: cuenta los títulos que cumplen ----------
def contar_titulos(matriz, umbral, anio_limite):
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        # Deben cumplirse LAS DOS condiciones al mismo tiempo
        if calificacion >= umbral and anio >= anio_limite:
            contador = contador + 1
    return contador


# ---------- Programa principal ----------
def principal():
    mostrar_catalogo(catalogo)
    total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)
    print(f"Criterios: calificación >= {UMBRAL_CALIFICACION} "
          f"y año >= {ANIO_LIMITE}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")


principal()
