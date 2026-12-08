"""
Laboratorio 10: Búsqueda Secuencial y Binaria (Semana 10)
Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este laborotario usé el apoyo de Gemini y Claude para implementar y revisar la búsqueda
secuencial y las versiones iterativa y recursiva de la búsqueda binaria,
comparar sus tiempos de ejecución con el módulo time en arreglos ordenados
de distintos tamaños
"""

import random
import time


def busqueda_secuencial(arr: list[int], objetivo: int) -> int:
    """
    Busca 'objetivo' elemento por elemento desde el inicio.
    Retorna el índice si lo encuentra o -1 si no está.
    Complejidad temporal: O(n). Funciona en arreglos ordenados o desordenados.
    """
    for i, valor in enumerate(arr):
        if valor == objetivo:
            return i
    return -1


def busqueda_binaria_iterativa(arr: list[int], objetivo: int) -> int:
    """
    Busca 'objetivo' en un arreglo ORDENADO de forma ascendente usando punteros.
    Retorna el índice si lo encuentra o -1 si no está.
    Complejidad temporal: O(log n).
    """
    izq = 0
    der = len(arr) - 1

    while izq <= der:
        mid = (izq + der) // 2
        if arr[mid] == objetivo:
            return mid
        elif arr[mid] < objetivo:
            izq = mid + 1
        else:
            der = mid - 1

    return -1


def busqueda_binaria_recursiva(
    arr: list[int], objetivo: int, izq: int = 0, der: int | None = None
) -> int:
    """
    Busca 'objetivo' en un arreglo ORDENADO de forma ascendente de manera recursiva.
    Retorna el índice si lo encuentra o -1 si no está.
    Complejidad temporal: O(log n).
    """
    if der is None:
        der = len(arr) - 1

    if izq > der:  # Caso base: espacio de búsqueda vacío
        return -1

    mid = (izq + der) // 2
    if arr[mid] == objetivo:  # Caso base: encontrado
        return mid
    elif arr[mid] < objetivo:
        return busqueda_binaria_recursiva(arr, objetivo, mid + 1, der)
    else:
        return busqueda_binaria_recursiva(arr, objetivo, izq, mid - 1)


def trazar_ejemplos() -> None:
    """Verifica el trazado de búsqueda binaria en el arreglo de ejemplo."""
    datos = [5, 10, 20, 30, 40, 50, 60, 70, 80]
    print("Arreglo ordenado:", datos)
    print("Buscar 40 (iterativa):", busqueda_binaria_iterativa(datos, 40))
    print("Buscar 40 (recursiva):", busqueda_binaria_recursiva(datos, 40))
    print("Buscar 35 (iterativa):", busqueda_binaria_iterativa(datos, 35))
    print("Buscar 35 (recursiva):", busqueda_binaria_recursiva(datos, 35))
    print("-" * 75)


def medir_busqueda(func, datos: list[int], objetivo: int, repeticiones: int = 200) -> float:
    """Mide el tiempo promedio (en milisegundos) de varias ejecuciones."""
    inicio = time.perf_counter()
    for _ in range(repeticiones):
        func(datos, objetivo)
    fin = time.perf_counter()
    return ((fin - inicio) / repeticiones) * 1000


def ejecutar_comparacion() -> None:
    rng = random.Random(42)
    tamanos = [1_000, 10_000, 100_000]

    encabezado = (
        f"{'Tamaño (n)':<12} | {'Secuencial (ms)':<16} | "
        f"{'Bin. Iterativa (ms)':<20} | {'Bin. Recursiva (ms)':<20}"
    )
    print(encabezado)
    print("-" * len(encabezado))

    for n in tamanos:
        arreglo_ordenado = list(range(n))
        # Buscamos un valor presente cerca del final para forzar un recorrido largo
        objetivo = arreglo_ordenado[int(n * 0.9)]
        # Mezclamos una copia solo para la búsqueda secuencial en caso desordenado
        arreglo_desordenado = arreglo_ordenado.copy()
        rng.shuffle(arreglo_desordenado)
        # Aseguramos ubicar el mismo valor o probar sobre el mismo escenario ordenado
        t_sec = medir_busqueda(busqueda_secuencial, arreglo_ordenado, objetivo)
        t_bin_it = medir_busqueda(busqueda_binaria_iterativa, arreglo_ordenado, objetivo)
        t_bin_rec = medir_busqueda(busqueda_binaria_recursiva, arreglo_ordenado, objetivo)

        print(
            f"{n:<12} | {t_sec:<16.5f} | "
            f"{t_bin_it:<20.5f} | {t_bin_rec:<20.5f}"
        )


"""
TRAZADO DE BÚSQUEDA BINARIA SOBRE [5, 10, 20, 30, 40, 50, 60, 70, 80]:

- Caso 1: Buscar 40
  izq=0, der=8 -> mid=4 -> arr[4] es 40. Coincide a la primera y devuelve el
  índice 4.

- Caso 2: Buscar 35 (no existe en el arreglo)
  1. izq=0, der=8 -> mid=4 (valor 40). Como 40 > 35, descartamos la mitad
     derecha y movemos der a mid - 1 = 3.
  2. izq=0, der=3 -> mid=1 (valor 10). Como 10 < 35, descartamos la mitad
     izquierda y movemos izq a mid + 1 = 2.
  3. izq=2, der=3 -> mid=2 (valor 20). Como 20 < 35, movemos izq a mid + 1 = 3.
  4. izq=3, der=3 -> mid=3 (valor 30). Como 30 < 35, movemos izq a mid + 1 = 4.
  Ahora izq (4) es mayor que der (3), así que el rango quedó vacío y la
  función devuelve -1.

CONCLUSIÓN
La búsqueda secuencial es sencilla y sirve cuando los datos no están ordenados
o la lista es pequeña, pero revisar uno por uno se vuelve lento cuando n crece
(O(n)). La búsqueda binaria recorta el problema a la mitad en cada paso
(O(log n)), lo que se nota muchísimo en listas grandes, pero exige que los
datos estén ordenados previamente. Entre ambas versiones, la iterativa ahorra
llamadas en la pila y la recursiva es muy legible siempre que se cuide el caso
base.
"""


if __name__ == "__main__":
    trazar_ejemplos()
    ejecutar_comparacion()
