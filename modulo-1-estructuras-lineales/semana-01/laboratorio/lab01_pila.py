class Pila:
    def __init__(self):
        self.elementos = []

    def is_empty(self):
        return len(self.elementos) == 0

    def push(self, dato):
        self.elementos.append(dato)

    def pop(self):
        if not self.is_empty():
            return self.elementos.pop()
        return "La pila está vacía"

    def peek(self):
        if not self.is_empty():
            return self.elementos[-1]
        return "La pila está vacía"

# CASOS DE PRUEBA
if __name__ == "__main__":
    mi_pila = Pila()
    
    print("¿Está vacía?", mi_pila.is_empty())
    
    mi_pila.push("Dato 1")
    mi_pila.push("Dato 2")
    mi_pila.push("Dato 3")
    print("Elemento en el tope (peek):", mi_pila.peek())
    
    print("Quitando elemento:", mi_pila.pop())

    print("Nuevo tope:", mi_pila.peek())
    
    print("¿Está vacía ahora?", mi_pila.is_empty())