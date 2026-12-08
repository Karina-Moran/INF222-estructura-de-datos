"""
Laboratorio 12:

Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este lab usé el apoyo de Gemini para estructurar las clases NodoArbol y
ArbolBinario, implementar los recorridos recursivos (inorden, preorden y
postorden) junto con el recorrido por niveles (BFS).
"""

from collections import deque
from typing import Any


class NodoArbol:
    """Representa un nodo de un árbol binario con hasta dos hijos."""

    def __init__(self, dato: Any, hijo_izq: "NodoArbol | None" = None, hijo_der: "NodoArbol | None" = None) -> None:
        self.dato = dato
        self.hijo_izq = hijo_izq
        self.hijo_der = hijo_der


class ArbolBinario:
    """Árbol binario con recorridos en profundidad (DFS) y por anchura (BFS)."""

    def __init__(self, raiz: NodoArbol | None = None) -> None:
        self.raiz = raiz

    def inorden(self, nodo: NodoArbol | None = None, _inicio: bool = True) -> list[Any]:
        """Recorrido Inorden (izquierda -> raíz -> derecha)."""
        actual = self.raiz if _inicio else nodo
        if actual is None:
            return []
        return (
            self.inorden(actual.hijo_izq, _inicio=False)
            + [actual.dato]
            + self.inorden(actual.hijo_der, _inicio=False)
        )

    def preorden(self, nodo: NodoArbol | None = None, _inicio: bool = True) -> list[Any]:
        """Recorrido Preorden (raíz -> izquierda -> derecha)."""
        actual = self.raiz if _inicio else nodo
        if actual is None:
            return []
        return (
            [actual.dato]
            + self.preorden(actual.hijo_izq, _inicio=False)
            + self.preorden(actual.hijo_der, _inicio=False)
        )

    def postorden(self, nodo: NodoArbol | None = None, _inicio: bool = True) -> list[Any]:
        """Recorrido Postorden (izquierda -> derecha -> raíz)."""
        actual = self.raiz if _inicio else nodo
        if actual is None:
            return []
        return (
            self.postorden(actual.hijo_izq, _inicio=False)
            + self.postorden(actual.hijo_der, _inicio=False)
            + [actual.dato]
        )

    def por_niveles(self) -> list[Any]:
        """Recorrido por niveles (BFS) usando una cola (deque)."""
        if self.raiz is None:
            return []
        recorrido: list[Any] = []
        cola: deque[NodoArbol] = deque([self.raiz])
        while cola:
            nodo = cola.popleft()
            recorrido.append(nodo.dato)
            if nodo.hijo_izq is not None:
                cola.append(nodo.hijo_izq)
            if nodo.hijo_der is not None:
                cola.append(nodo.hijo_der)
        return recorrido


def construir_arbol_ejemplo() -> ArbolBinario:
    """
    Construccion del arbol
            10
           /  \
          5    20
         / \     \
        3   7    30
    """
    raiz = NodoArbol(
        10,
        hijo_izq=NodoArbol(
            5,
            hijo_izq=NodoArbol(3),
            hijo_der=NodoArbol(7),
        ),
        hijo_der=NodoArbol(
            20,
            hijo_der=NodoArbol(30),
        ),
    )
    return ArbolBinario(raiz)


"""
EXPLICACIÓN
Conectar recursividad con árboles resulta natural porque cada subárbol es un
problema más pequeño del mismo tipo, y el caso base llega cuando un hijo es
None. En el árbol de ejemplo:
- Preorden (10, 5, 3, 7, 20, 30) visita primero cada nodo antes que sus hijos,
  lo que sirve para guardar o reconstruir la estructura.
- Inorden (3, 5, 7, 10, 20, 30) recorre izquierda, raíz y derecha; en un árbol
  ordenado como este muestra los valores en orden ascendente.
- Postorden (3, 7, 5, 30, 20, 10) resuelve primero ambos hijos antes de la
  raíz, útil cuando dependes de resultados inferiores o vas a liberar nodos.
- Por niveles (10, 5, 20, 3, 7, 30) usa una cola para avanzar capa por capa,
  sirviendo como base directa para entender BFS en grafos.
"""


if __name__ == "__main__":
    arbol = construir_arbol_ejemplo()
    print("Inorden (izq-raíz-der):   ", arbol.inorden())
    print("Preorden (raíz-izq-der):  ", arbol.preorden())
    print("Postorden (izq-der-raíz): ", arbol.postorden())
    print("Por niveles (BFS):        ", arbol.por_niveles())
