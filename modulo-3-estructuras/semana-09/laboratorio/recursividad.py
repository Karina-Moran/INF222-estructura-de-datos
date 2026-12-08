"""
Laboratorio 9: Algoritmos de Ordenación
Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este lab usé el apoyo de Gemini para estructurar las implementaciones de
burbuja, selección, inserción y merge sort, organizar la medición de tiempos
con el módulo time en distintos escenarios
"""

import random
import time


def bubble_sort(arr: list[int]) -> list[int]:
    """Ordena una copia de la lista usando burbuja (con corte temprano)."""
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        hubo_intercambio = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                hubo_intercambio = True
        if not hubo_intercambio:
            break
    return a


def selection_sort(arr: list[int]) -> list[int]:
    """Ordena una copia de la lista usando selección."""
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
    return a


def insertion_sort(arr: list[int]) -> list[int]:
    """Ordena una copia de la lista usando inserción."""
    a = arr.copy()
    for i in range(1, len(a)):
        clave = a[i]
        j = i - 1
        while j >= 0 and a[j] > clave:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = clave
    return a


def merge_sort(arr: list[int]) -> list[int]:
    """Ordena una lista usando merge sort (divide y vencer, O(n log n))."""
    if len(arr) <= 1:
        return arr.copy()
    medio = len(arr) // 2
    izquierda = merge_sort(arr[:medio])
    derecha = merge_sort(arr[medio:])
    return _merge(izquierda, derecha)


def _merge(izq: list[int], der: list[int]) -> list[int]:
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def trazar_ejemplo() -> None:
    """Muestra el trazado sobre el arreglo inicial [5, 3, 8, 1, 4]."""
    base = [5, 3, 8, 1, 4]
    print("Arreglo inicial:", base)
    print("Burbuja:  ", bubble_sort(base))
    print("Selección:", selection_sort(base))
    print("Inserción:", insertion_sort(base))
    print("Merge Sort:", merge_sort(base))
    print("-" * 65)


def generar_escenarios(tamano: int, seed: int = 42) -> dict[str, list[int]]:
    rng = random.Random(seed)
    ordenado = list(range(tamano))
    inverso = list(range(tamano, 0, -1))
    aleatorio = ordenado.copy()
    rng.shuffle(aleatorio)
    return {
        "aleatorio": aleatorio,
        "ordenado": ordenado,
        "inverso": inverso,
    }


def medir_tiempo(func, datos: list[int]) -> float:
    inicio = time.perf_counter()
    func(datos)
    fin = time.perf_counter()
    return (fin - inicio) * 1000  # milisegundos


def ejecutar_benchmark() -> None:
    tamanos = [100, 500, 2000]
    algoritmos = [
        ("Burbuja", bubble_sort),
        ("Selección", selection_sort),
        ("Inserción", insertion_sort),
        ("Merge Sort", merge_sort),
    ]

    print(f"{'Tamaño':<8} | {'Estado':<10} | {'Burbuja (ms)':<13} | {'Selección (ms)':<15} | {'Inserción (ms)':<15} | {'Merge Sort (ms)':<15}")
    print("-" * 92)

    for n in tamanos:
        escenarios = generar_escenarios(n)
        for estado, datos in escenarios.items():
            tiempos = [f"{medir_tiempo(fn, datos):.3f}" for _, fn in algoritmos]
            print(f"{n:<8} | {estado:<10} | {tiempos[0]:<13} | {tiempos[1]:<15} | {tiempos[2]:<15} | {tiempos[3]:<15}")

"""
CONCLUSIÓN
Al probar estos algoritmos en distintas condiciones, se nota claramente que los
métodos básicos como burbuja, selección e inserción son fáciles de entender y
útiles para listas pequeñas, pero cuando el tamaño crece o los datos vienen
desordenados se vuelven lentos por su costo cuadrático.
"""
if __name__ == "__main__":
    trazar_ejemplo()
    ejecutar_benchmark()
