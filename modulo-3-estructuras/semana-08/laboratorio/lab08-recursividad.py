"""
Laboratorio 8: Recursividad
Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este lab usé el apoyo de Gemini para obtener y revisar el trazado paso a
paso de fibonacci(5), aclarar dudas sobre el funcionamiento de la pila de
llamadas, los casos base y recursivos, y la diferencia de eficiencia frente a
alternativas iterativas o con memoización. Toda la explicación final y el
diagrama ASCII de la pila fueron revisados y redactados con mis propias
palabras para asegurar que comprendo el proceso.
"""

from functools import lru_cache


def factorial(n: int) -> int:
    """Calcula n! de forma recursiva para n >= 0."""
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if n == 0 or n == 1:  # Caso base
        return 1
    return n * factorial(n - 1)  # Caso recursivo (recursividad directa)


def fibonacci(n: int) -> int:
    """
    Calcula el n-ésimo número de Fibonacci de forma recursiva ingenua:
    fib(0) = 0, fib(1) = 1, fib(n) = fib(n-1) + fib(n-2).
    Nota: Complejidad O(2^n) por recalcular subproblemas; usar solo para n pequeño.
    """
    if n < 0:
        raise ValueError("Fibonacci no está definido para números negativos.")
    if n <= 1:  # Caso base
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  # Caso recursivo

@lru_cache(maxsize=None)
def fibonacci_memo(n: int) -> int:
    """Alternativa eficiente con memoización (O(n) en tiempo)."""
    if n < 0:
        raise ValueError("Fibonacci no está definido para números negativos.")
    if n <= 1:
        return n
    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)


def fibonacci_iterativo(n: int) -> int:
    """Alternativa iterativa eficiente (O(n) en tiempo, O(1) en espacio)."""
    if n < 0:
        raise ValueError("Fibonacci no está definido para números negativos.")
    if n <= 1:
        return n
    anterior, actual = 0, 1
    for _ in range(2, n + 1):
        anterior, actual = actual, anterior + actual
    return actual


def torres_de_hanoi(n: int, origen: str = "A", auxiliar: str = "B", destino: str = "C") -> None:
    """Imprime los movimientos necesarios para resolver las Torres de Hanoi con n discos."""
    if n < 1:
        return
    if n == 1:  # Caso base: mover un solo disco directamente
        print(f"Mover disco 1 de {origen} a {destino}")
        return
    # 1. Mover n-1 discos de origen a auxiliar usando destino como apoyo
    torres_de_hanoi(n - 1, origen, destino, auxiliar)
    # 2. Mover el disco más grande de origen a destino
    print(f"Mover disco {n} de {origen} a {destino}")
    # 3. Mover n-1 discos de auxiliar a destino usando origen como apoyo
    torres_de_hanoi(n - 1, auxiliar, origen, destino)


"""
===============================================================================
TRAZADO DE fibonacci(5) 
Mi definición 
===============================================================================
Para calcular fibonacci(5), la función necesita primero fibonacci(4) y luego
fibonacci(3). Como en Python la expresión `fibonacci(n-1) + fibonacci(n-2)` se
evalúa de izquierda a derecha, el programa baja primero por toda la rama
izquierda hasta llegar a los casos base (0 y 1), y a medida que esos valores
regresan va resolviendo las ramas derechas pendientes.

¿Por qué se repite trabajo?
Si miras el árbol, fibonacci(3) se calcula dos veces, fibonacci(2) tres veces,
fibonacci(1) cinco veces y fibonacci(0) tres veces. En total se hacen 15 llamadas
para n = 5; si n crece, la cantidad de llamadas sube exponencialmente (O(2^n)).

Diagrama ASCII del árbol / pila de llamadas para fibonacci(5):

                        fib(5) -> 3 + 2 = 5
                       /                   \
          fib(4) -> 2 + 1 = 3           fib(3) -> 1 + 1 = 2
           /               \             /               \
   fib(3) -> 1+1=2     fib(2) -> 1+0=1  fib(2) -> 1+0=1  fib(1) -> 1 [base]
    /           \         /       \      /       \
fib(2)->1+0=1 fib(1)->1 fib(1)->1 fib(0)->0 fib(1)->1 fib(0)->0
 /       \     [base]    [base]    [base]    [base]    [base]
fib(1)->1 fib(0)->0
[base]    [base]

Orden resumido de lo que ocurre:
1. Se abre fib(5) -> llama a fib(4) -> fib(3) -> fib(2) -> fib(1) (retorna 1) y
   fib(0) (retorna 0). Ahí fib(2) devuelve 1.
2. En fib(3), su rama derecha fib(1) devuelve 1; sumando 1 + 1, fib(3) devuelve 2.
3. En fib(4), su rama derecha fib(2) calcula fib(1)=1 y fib(0)=0, devolviendo 1.
   Con eso, fib(4) suma 2 + 1 = 3.
4. Ahora fib(5) evalúa su rama derecha: fib(3), que vuelve a calcular fib(2)
   (1 + 0 = 1) y fib(1) (1), devolviendo 2.
5. Finalmente, fib(5) suma 3 + 2 y retorna 5.
===============================================================================
"""


if __name__ == "__main__":
    print("factorial(4):", factorial(4))
    print("fibonacci(5):", fibonacci(5))
    print("fibonacci_memo(5):", fibonacci_memo(5))
    print("fibonacci_iterativo(5):", fibonacci_iterativo(5))
    print("\nTorres de Hanoi (3 discos de A a C):")
    torres_de_hanoi(3, "A", "B", "C")
