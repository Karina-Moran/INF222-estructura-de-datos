"""
Laboratorio 13: Árbol Binario de Búsqueda (BST)
Estudiante: Karina Morán
DECLARACIÓN DE USO DE IA:
En este laboratorio usé el apoyo de Gemini para implementar y revisar las operaciones
de insertar, buscar y eliminar en un BST, comparar la profundidad en árboles
balanceados frente a degenerados, investigar la rotación simple en AVL.
"""

from typing import Any


class NodoBST:
    """Nodo de un árbol binario de búsqueda."""

    def __init__(self, dato: Any) -> None:
        self.dato = dato
        self.izq: "NodoBST | None" = None
        self.der: "NodoBST | None" = None


class ArbolBinarioBusqueda:
    """Implementación de un Árbol Binario de Búsqueda (BST)."""

    def __init__(self) -> None:
        self.raiz: NodoBST | None = None

    def insertar(self, dato: Any) -> None:
        """Inserta un valor respetando la propiedad del BST (izq < nodo < der)."""
        self.raiz = self._insertar_rec(self.raiz, dato)

    def _insertar_rec(self, nodo: NodoBST | None, dato: Any) -> NodoBST:
        if nodo is None:
            return NodoBST(dato)
        if dato < nodo.dato:
            nodo.izq = self._insertar_rec(nodo.izq, dato)
        elif dato > nodo.dato:
            nodo.der = self._insertar_rec(nodo.der, dato)
        # Si dato == nodo.dato, no duplicamos en este BST básico
        return nodo

    def buscar(self, objetivo: Any) -> bool:
        """Retorna True si 'objetivo' existe en el BST, False en caso contrario."""
        actual = self.raiz
        while actual is not None:
            if objetivo == actual.dato:
                return True
            if objetivo < actual.dato:
                actual = actual.izq
            else:
                actual = actual.der
        return False

    def _minimo_nodo(self, nodo: NodoBST) -> NodoBST:
        """Encuentra el nodo con el valor mínimo en un subárbol (sucesor inorden)."""
        actual = nodo
        while actual.izq is not None:
            actual = actual.izq
        return actual

    def eliminar(self, dato: Any) -> None:
        """Elimina 'dato' atendiendo a los 3 casos: hoja, 1 hijo y 2 hijos."""
        self.raiz = self._eliminar_rec(self.raiz, dato)

    def _eliminar_rec(self, nodo: NodoBST | None, dato: Any) -> NodoBST | None:
        if nodo is None:
            return None

        if dato < nodo.dato:
            nodo.izq = self._eliminar_rec(nodo.izq, dato)
        elif dato > nodo.dato:
            nodo.der = self._eliminar_rec(nodo.der, dato)
        else:
            # Caso 1 y Caso 2: sin hijo izquierdo o sin hijo derecho
            if nodo.izq is None:
                return nodo.der
            if nodo.der is None:
                return nodo.izq

            # Caso 3: dos hijos -> reemplazar con sucesor inorden (mínimo del subárbol derecho)
            sucesor = self._minimo_nodo(nodo.der)
            nodo.dato = sucesor.dato
            nodo.der = self._eliminar_rec(nodo.der, sucesor.dato)

        return nodo

    def inorden(self) -> list[Any]:
        """Devuelve los elementos ordenados de forma ascendente."""
        resultado: list[Any] = []
        self._inorden_rec(self.raiz, resultado)
        return resultado

    def _inorden_rec(self, nodo: NodoBST | None, resultado: list[Any]) -> None:
        if nodo is not None:
            self._inorden_rec(nodo.izq, resultado)
            resultado.append(nodo.dato)
            self._inorden_rec(nodo.der, resultado)

    def profundidad_maxima(self) -> int:
        """
        Calcula la profundidad/altura máxima del árbol en aristas
        (árbol vacío = -1, solo raíz = 0).
        """
        return self._profundidad_rec(self.raiz)

    def _profundidad_rec(self, nodo: NodoBST | None) -> int:
        if nodo is None:
            return -1
        return 1 + max(self._profundidad_rec(nodo.izq), self._profundidad_rec(nodo.der))


def probar_eliminacion_ejemplo() -> None:
    """Prueba los casos de eliminación, incluyendo el ejemplo de eliminar 10."""
    bst = ArbolBinarioBusqueda()
    for val in [10, 5, 20, 12, 30, 15]:
        bst.insertar(val)

    print("Inorden inicial:         ", bst.inorden())
    bst.eliminar(10)  # Caso 3: raíz con dos hijos (sucesor inorden = 12)
    print("Tras eliminar 10 (2 hijos):", bst.inorden())
    bst.eliminar(15)  # Caso 1: hoja
    print("Tras eliminar 15 (hoja):   ", bst.inorden())
    bst.eliminar(20)  # Caso 2: un hijo (30)
    print("Tras eliminar 20 (1 hijo): ", bst.inorden())
    print("-" * 70)


def comparar_balanceado_vs_degenerado() -> None:
    """Compara profundidad resultante al insertar en orden equilibrado vs. creciente."""
    n = 15
    balanceado = ArbolBinarioBusqueda()
    for val in [8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7, 9, 11, 13, 15]:
        balanceado.insertar(val)

    degenerado = ArbolBinarioBusqueda()
    for val in range(1, n + 1):
        degenerado.insertar(val)

    print(f"Árbol balanceado ({n} nodos) -> profundidad máx: {balanceado.profundidad_maxima()}")
    print(f"Árbol degenerado ({n} nodos) -> profundidad máx: {degenerado.profundidad_maxima()}")
    print("¿Existe el 14 en balanceado?:", balanceado.buscar(14))
    print("¿Existe el 14 en degenerado?: ", degenerado.buscar(14))


"""
===============================================================================
ROTACIÓN SIMPLE EN AVL
===============================================================================
Un árbol AVL mantiene la propiedad de BST pero exige que en cada nodo el
factor de balance (altura_der - altura_izq) esté en {-1, 0, 1}. Cuando una
inserción o eliminación rompe ese equilibrio, se aplica una rotación para
recuperar la altura logarítmica.

Ejemplo de ROTACIÓN SIMPLE A LA DERECHA
Se inserta 10, luego 5, luego 2; el nodo 10 queda desequilibrado hacia la
izquierda (factor de balance = -2). Al rotar a la derecha sobre 10, 5 sube
como nueva raíz, 2 queda a su izquierda y 10 pasa a ser su hijo derecho:

      Antes (desbalanceado)              Después (rotación simple derecha)
             10                                      5
            /                                      /   \
           5                                      2     10
          /
         2

De forma simétrica, una rotación simple a la izquierda ocurre cuando el
desbalance es hacia la derecha (caso Derecha-Derecha) y sube el hijo derecho
como nueva raíz.

CONCLUSIÓN:
El BST es muy práctico porque mantener los datos ordenados permite buscar e
insertar rápido cuando el árbol está equilibrado (O(log n)), y su recorrido
inorden ya entrega los elementos ordenados. Sin embargo, si los datos entran
ordenados se vuelve una cadena (O(n)), por lo que en sistemas reales como
índices de bases de datos se recurre a árboles balanceados como AVL o B-trees.
===============================================================================
"""


if __name__ == "__main__":
    probar_eliminacion_ejemplo()
    comparar_balanceado_vs_degenerado()
