"""
Laboratorio 14: Grafo + BFS + DFS 
Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este lab usé el apoyo de Gemini y ChatGpt para implementar la clase Grafo con lista
de adyacencia, generar su matriz de adyacencia, programar BFS y DFS, modelar
la red de ciudades de Panamá
"""

from collections import deque
from typing import Any


class Grafo:
    """Representación de un grafo mediante lista de adyacencia."""

    def __init__(self, dirigido: bool = False) -> None:
        self.dirigido = dirigido
        self.adyacencia: dict[Any, list[Any]] = {}

    def agregar_vertice(self, vertice: Any) -> None:
        if vertice not in self.adyacencia:
            self.adyacencia[vertice] = []

    def agregar_arista(self, origen: Any, destino: Any) -> None:
        self.agregar_vertice(origen)
        self.agregar_vertice(destino)
        if destino not in self.adyacencia[origen]:
            self.adyacencia[origen].append(destino)
        if not self.dirigido and origen not in self.adyacencia[destino]:
            self.adyacencia[destino].append(origen)

    def matriz_adyacencia(self) -> tuple[list[Any], list[list[int]]]:
        """Devuelve la lista de vértices y su matriz n x n (1 si hay arista, 0 si no)."""
        vertices = list(self.adyacencia.keys())
        indice = {v: i for i, v in enumerate(vertices)}
        n = len(vertices)
        matriz = [[0] * n for _ in range(n)]
        for u, vecinos in self.adyacencia.items():
            for v in vecinos:
                matriz[indice[u]][indice[v]] = 1
        return vertices, matriz

    def bfs(self, inicio: Any) -> list[Any]:
        """Recorrido en anchura (nivel por nivel) usando una cola."""
        if inicio not in self.adyacencia:
            return []
        visitados: set[Any] = {inicio}
        orden: list[Any] = []
        cola: deque[Any] = deque([inicio])

        while cola:
            actual = cola.popleft()
            orden.append(actual)
            for vecino in self.adyacencia[actual]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
        return orden

    def dfs_recursivo(self, inicio: Any) -> list[Any]:
        """Recorrido en profundidad recursivo."""
        if inicio not in self.adyacencia:
            return []
        visitados: set[Any] = set()
        orden: list[Any] = []

        def _visitar(vertice: Any) -> None:
            visitados.add(vertice)
            orden.append(vertice)
            for vecino in self.adyacencia[vertice]:
                if vecino not in visitados:
                    _visitar(vecino)

        _visitar(inicio)
        return orden

    def dfs_iterativo(self, inicio: Any) -> list[Any]:
        """Recorrido en profundidad iterativo usando una pila explícita."""
        if inicio not in self.adyacencia:
            return []
        visitados: set[Any] = set()
        orden: list[Any] = []
        pila: list[Any] = [inicio]

        while pila:
            actual = pila.pop()
            if actual not in visitados:
                visitados.add(actual)
                orden.append(actual)
                # Se apilan en reversa para visitar los vecinos en su orden natural
                for vecino in reversed(self.adyacencia[actual]):
                    if vecino not in visitados:
                        pila.append(vecino)
        return orden


def probar_grafo_ejemplo() -> None:
    """
    Grafo del ejemplo:
      A - B - D
      |   |
      C   E
    """
    g = Grafo(dirigido=False)
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E")]:
        g.agregar_arista(u, v)

    print("Lista de adyacencia (ejemplo):", g.adyacencia)
    print("BFS desde A:                  ", g.bfs("A"))
    print("DFS recursivo desde A:         ", g.dfs_recursivo("A"))
    print("DFS iterativo desde A:         ", g.dfs_iterativo("A"))
    print("-" * 70)


def probar_red_panama() -> None:
    """Red conectada de ciudades de Panamá (tarea / trabajo autónomo)."""
    panama = Grafo(dirigido=False)
    conexiones = [
        ("Ciudad de Panamá", "Colón"),
        ("Ciudad de Panamá", "La Chorrera"),
        ("La Chorrera", "Penonomé"),
        ("Penonomé", "Santiago"),
        ("Santiago", "David"),
        ("David", "Boquete"),
    ]
    for origen, destino in conexiones:
        panama.agregar_arista(origen, destino)

    print("Red de ciudades de Panamá - BFS desde Ciudad de Panamá:")
    print(" ", panama.bfs("Ciudad de Panamá"))
    print("Red de ciudades de Panamá - DFS desde Ciudad de Panamá:")
    print(" ", panama.dfs_recursivo("Ciudad de Panamá"))


"""
Conclusión 
Representar un grafo con lista de adyacencia ahorra espacio cuando hay pocas
aristas frente a la matriz n x n, mientras que la matriz permite consultar si
existe una arista en tiempo constante. BFS explora por capas usando una cola
y resulta ideal para hallar caminos mínimos en grafos sin peso; DFS baja
profundamente por una rama antes de retroceder y sirve
mucho para explorar rutas o detectar ciclos. Probarlo en una red de ciudades
de Panamá ayuda a ver cómo los vértices y aristas modelan conexiones reales.
"""


if __name__ == "__main__":
    probar_grafo_ejemplo()
    probar_red_panama()
