"""
Taller Integrador 
Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este taller usé el apoyo de Gemini para organizar una solución integradora
que combina ordenación, búsqueda binaria repetida y funciones recursivas
auxiliares.
"""


def merge_sort(arr: list[int]) -> list[int]:
    """Ordena una lista usando merge sort (recursivo, O(n log n))."""
    if len(arr) <= 1:
        return arr.copy()
    medio = len(arr) // 2
    izq = merge_sort(arr[:medio])
    der = merge_sort(arr[medio:])
    return _mezclar(izq, der)


def _mezclar(izq: list[int], der: list[int]) -> list[int]:
    """Mezcla dos sublistas ordenadas en una sola lista ordenada."""
    resultado: list[int] = []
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


def busqueda_binaria(arr_ordenado: list[int], objetivo: int) -> int:
    """
    Busca 'objetivo' en una lista ORDENADA de forma iterativa (O(log n)).
    Devuelve el índice si lo encuentra o -1 si no existe.
    """
    izq, der = 0, len(arr_ordenado) - 1
    while izq <= der:
        mid = (izq + der) // 2
        if arr_ordenado[mid] == objetivo:
            return mid
        if arr_ordenado[mid] < objetivo:
            izq = mid + 1
        else:
            der = mid - 1
    return -1


def contar_ocurrencias_recursivo(arr_ordenado: list[int], objetivo: int, idx: int = 0) -> int:
    """
    Función recursiva auxiliar: cuenta cuántas veces aparece 'objetivo'
    en 'arr_ordenado' a partir del índice 'idx'.
    """
    if idx >= len(arr_ordenado):  # Caso base: fin del arreglo
        return 0
    # Como está ordenado, si el valor actual supera al objetivo ya no aparecerá más
    if arr_ordenado[idx] > objetivo:
        return 0
    coincidencia = 1 if arr_ordenado[idx] == objetivo else 0
    return coincidencia + contar_ocurrencias_recursivo(arr_ordenado, objetivo, idx + 1)


def suma_rango_recursivo(arr_ordenado: list[int], izq: int, der: int) -> int:
    """
    Función recursiva auxiliar: suma los elementos de arr_ordenado[izq:der+1]
    usando dividir y vencer.
    """
    if izq > der:  # Caso base: rango vacío
        return 0
    if izq == der:  # Caso base: un solo elemento
        return arr_ordenado[izq]
    mid = (izq + der) // 2
    return suma_rango_recursivo(arr_ordenado, izq, mid) + suma_rango_recursivo(
        arr_ordenado, mid + 1, der
    )


def resolver_taller(datos_desordenados: list[int], consultas: list[int]) -> None:
    """Integra ordenación, múltiples búsquedas binarias y auxiliares recursivas."""
    print("Conjunto inicial desordenado:", datos_desordenados)
    ordenados = merge_sort(datos_desordenados)
    print("Conjunto ordenado:           ", ordenados)
    print("\nConsultas con búsqueda binaria y conteo recursivo:")

    for objetivo in consultas:
        pos = busqueda_binaria(ordenados, objetivo)
        veces = contar_ocurrencias_recursivo(ordenados, objetivo)
        if pos != -1:
            print(f"  - Valor {objetivo}: encontrado (índice de referencia {pos}), aparece {veces} vez/veces.")
        else:
            print(f"  - Valor {objetivo}: no encontrado ({veces} ocurrencias).")

    if ordenados:
        total = suma_rango_recursivo(ordenados, 0, len(ordenados) - 1)
        print(f"\nSuma total calculada recursivamente: {total}")


"""
EXPLICACIÓN Y CONCLUSIÓN DEL TALLER:
Ordenar primero permite aplicar búsqueda binaria en cada consulta repetida:
pagamos el costo de ordenar una vez y luego cada búsqueda toma O(log n) en vez
de recorrer toda la lista cada vez. Las funciones recursivas auxiliares ayudan
a dividir problemas (como sumar rangos o recorrer hasta un corte) siempre que
tengan un caso base claro que evite ciclos infinitos o desbordar la pila.
"""


if __name__ == "__main__":
    muestra = [42, 15, 8, 23, 42, 4, 16, 23, 99, 15]
    objetivos_a_buscar = [23, 42, 50, 4]
    resolver_taller(muestra, objetivos_a_buscar)
