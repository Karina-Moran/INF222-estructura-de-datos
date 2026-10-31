"""
Laboratorio 07: Listas Doblemente Enlazadas

DECLARACIÓN DE USO DE IA:
En este lab use el apoyo de Gemini para hacer correctamente la implementación 
de la lista doblemente enlazada y ver mas 
de los punteros 'anterior' y 'siguiente' tanto en los extremos 
como en los casos intermedios.
"""

class NodoDoble:
    """Clase que representa un nodo en una lista doblemente enlazada."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None


class ListaDoblementeEnlazada:
    """Clase que implementa la lista doblemente enlazada con referencias bidireccionales."""
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_al_inicio(self, dato):
        nuevo_nodo = NodoDoble(dato)
        if self.esta_vacia():
            self.cabeza = nuevo_nodo
        else:
            nuevo_nodo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo_nodo
            self.cabeza = nuevo_nodo

    def recorrer_hacia_adelante(self):
        actual = self.cabeza
        elementos = []
        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
        print(" ⇄ ".join(elementos))

    def eliminar_nodo(self, valor):
        actual = self.cabeza
        
        # Aqui se busca el nodo a eliminar
        while actual is not None and actual.dato != valor:
            actual = actual.siguiente
            
        if actual is None:
            return 
            
        if actual == self.cabeza and actual.siguiente is None:
            self.cabeza = None
            
        elif actual == self.cabeza:
            self.cabeza = actual.siguiente
            self.cabeza.anterior = None
            
    
        elif actual.siguiente is None:
            actual.anterior.siguiente = None
            
        else:
            actual.anterior.siguiente = actual.siguiente
            actual.siguiente.anterior = actual.anterior


# Bloque de prueba
if __name__ == "__main__":
    lista = ListaDoblementeEnlazada()
    lista.insertar_al_inicio(3)
    lista.insertar_al_inicio(2)
    lista.insertar_al_inicio(1)
    
    print("Recorrido hacia adelante:")
    lista.recorrer_hacia_adelante()
    
    print("\nEliminando el nodo con valor 2:")
    lista.eliminar_nodo(2)
    lista.recorrer_hacia_adelante()