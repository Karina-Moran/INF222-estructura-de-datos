"""
Laboratorio 05: Lista Enlazada Simple Completa

DECLARACIÓN DE USO DE IA:
En este lab use Gemini para estructurar las clases Nodo y ListaEnlazada,tambien
para entender mejor el tema.
"""

class Nodo:
    """Representa un elemento individual dentro de la lista enlazada."""
    def __init__(self, valor):
        self.valor = valor    # El dato que guardamos (ej. cédula, código, etc.)
        self.siguiente = None # El enlace al próximo nodo en memoria


class ListaEnlazada:
    """Implementación propia de una lista enlazada simple para el laboratorio."""
    # Aqui le estoy documentando cada paso 
    def __init__(self):
        self.cabeza = None    # Apunta al primer elemento de nuestra lista

    def esta_vacia(self):
        """Retorna True si todavía no hay ningún nodo registrado."""
        return self.cabeza is None

    def insertar_inicio(self, valor):
        """Agrega un nuevo nodo justo al comienzo de la lista en O(1)."""
        nuevo = Nodo(valor)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def recorrer_y_mostrar(self):
        """Imprime la lista completa conectando los nodos visualmente."""
        actual = self.cabeza
        elementos = []
        while actual is not None:
            elementos.append(str(actual.valor))
            actual = actual.siguiente
        print(" -> ".join(elementos) + " -> None")

    def buscar(self, valor_buscado):
        """Recorre la lista buscando un valor específico. Retorna True si lo encuentra."""
        actual = self.cabeza
        while actual is not None:
            if actual.valor == valor_buscado:
                return True
            actual = actual.siguiente
        return False


if __name__ == "__main__":
    print(" PRUEBAS DEL LABORATORIO 05: LISTA ENLAZADA SIMPLE")
    
    registro_estudiantes = ListaEnlazada()
    
    print(f"¿La lista está vacía al iniciar? {registro_estudiantes.esta_vacia()}")
    
    print("Agregando códigos de estudiantes...")
    registro_estudiantes.insertar_inicio("PE-2026-88")
    registro_estudiantes.insertar_inicio("PE-2026-45")
    registro_estudiantes.insertar_inicio("PE-2026-12")
    
    print("Estructura actual de la lista:")
    registro_estudiantes.recorrer_y_mostrar()
    
    # Aqui tambien usamos datos reales
    print(f"\n¿El código PE-2026-45 está registrado? {registro_estudiantes.buscar('PE-2026-45')}")
    print(f"¿El código PE-2026-99 está registrado? {registro_estudiantes.buscar('PE-2026-99')}")