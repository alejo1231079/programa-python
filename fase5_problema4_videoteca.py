# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 4: Videoteca digital
Estudiante: Alejandro Valbuena Rincón

Este programa recorre el catálogo de una videoteca y cuenta cuántos
títulos tienen una calificación mayor o igual a un umbral Y además
fueron lanzados en un año mayor o igual a un año límite.
"""

# ---------------------------------------------------------------
# Matriz con el catálogo
# Formato de cada fila: [Título, Año de lanzamiento, Calificación, Género]
# ---------------------------------------------------------------
catalogo = [
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Los Increíbles", 2004, 8.0, "Animación"],
    ["Avatar", 2009, 7.8, "Ciencia ficción"],
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Parásito", 2019, 8.5, "Suspenso"],
    ["Joker", 2019, 8.4, "Drama"],
]


# ---------------------------------------------------------------
# Función principal del problema
# ---------------------------------------------------------------
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    """Cuenta los títulos que cumplen las dos condiciones a la vez:
    calificación >= umbral_calificacion  Y  año >= anio_limite."""
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador = contador + 1
    return contador


# ---------------------------------------------------------------
# Funciones auxiliares para pedir y validar los datos
# ---------------------------------------------------------------
def pedir_calificacion():
    """Pide el umbral de calificación y repite hasta que sea un
    número entre 1 y 10."""
    while True:
        texto = input("Ingrese la calificación mínima (entre 1 y 10): ")
        try:
            valor = float(texto.replace(",", "."))
        except ValueError:
            print("  Dato no válido, escriba un número. Ejemplo: 8 o 8.5")
            continue
        if 1 <= valor <= 10:
            return valor
        print("  La calificación debe estar entre 1 y 10.")


def pedir_anio():
    """Pide el año límite y repite hasta que sea un año razonable."""
    while True:
        texto = input("Ingrese el año de lanzamiento límite (ej. 2010): ")
        try:
            valor = int(texto)
        except ValueError:
            print("  Dato no válido, escriba un año con números. Ejemplo: 2010")
            continue
        if 1888 <= valor <= 2026:
            return valor
        print("  El año debe estar entre 1888 y 2026.")


def mostrar_catalogo(matriz):
    """Imprime el catálogo completo en forma de tabla."""
    print("CATÁLOGO DE LA VIDEOTECA")
    print("-" * 56)
    print(f"{'Título':<18}{'Año':<8}{'Calif.':<9}{'Género'}")
    print("-" * 56)
    for fila in matriz:
        print(f"{fila[0]:<18}{fila[1]:<8}{fila[2]:<9}{fila[3]}")
    print("-" * 56)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    mostrar_catalogo(catalogo)
    print()
    umbral = pedir_calificacion()
    anio_limite = pedir_anio()

    total = contar_titulos(catalogo, umbral, anio_limite)

    print()
    print("RESULTADO")
    print(f"Criterios: calificación >= {umbral} y año >= {anio_limite}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()
