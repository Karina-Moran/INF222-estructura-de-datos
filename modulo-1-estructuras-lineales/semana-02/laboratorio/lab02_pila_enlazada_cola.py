"""
Laboratorio 02: Pilas Enlazadas, Colas y Expresiones

DECLARACIÓN DE USO DE IA:
Use asistencia de IA para repasar la lógica de los apuntadores 
en la Pila Enlazada y el manejo del tope al sacar elementos. 
Tambien la use para que me explique de mejor manera como crear el codigo de manera correcta
"""

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None


# EN ESTA PARTE CONSULTE A LA IA, CHAT Y GEMINI
class PilaEnlazada:
    def __init__(self):
        self.tope = None
        self.contador = 0

    def is_empty(self):
        return self.tope is None

    def push(self, valor):
        nuevo_nodo = Nodo(valor)
        nuevo_nodo.siguiente = self.tope
        self.tope = nuevo_nodo
        self.contador += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("La pila está vacía, no se puede hacer pop")
        valor_sacado = self.tope.valor
        self.tope = self.tope.siguiente
        self.contador -= 1
        return valor_sacado

    def peek(self):
        if self.is_empty():
            raise IndexError("La pila está vacía")
        return self.tope.valor

    def size(self):
        return self.contador

def verificar_parentesis(texto):
    pila = PilaEnlazada()
    parejas = {')': '(', ']': '[', '}': '{'}
    
    for caracter in texto:
        if caracter in "{[(":
            pila.push(caracter)
        elif caracter in "}])":
            if pila.is_empty():
                return False
            sacado = pila.pop()
            if sacado != parejas[caracter]:
                return False
                
    return pila.is_empty()

# AQUI TAMBIEN PARA EL FIFO
class Cola:
    def __init__(self):
        self.elementos = []

    def is_empty(self):
        return len(self.elementos) == 0

    def enqueue(self, item):
        self.elementos.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("La cola está vacía")
        return self.elementos.pop(0)

    def front(self):
        if self.is_empty():
            raise IndexError("La cola está vacía")
        return self.elementos[0]

    def size(self):
        return len(self.elementos)


def evaluar_postfija(expresion):
    pila = PilaEnlazada()
    pedazos = expresion.split()
    
    for parte in pedazos:
        if parte.isdigit():
            pila.push(int(parte))
        else:
            n2 = pila.pop()
            n1 = pila.pop()
            
            if parte == '+':
                pila.push(n1 + n2)
            elif parte == '-':
                pila.push(n1 - n2)
            elif parte == '*':
                pila.push(n1 * n2)
            elif parte == '/':
                pila.push(int(n1 / n2))
                
    return pila.pop()


if __name__ == "__main__":
    print("PRUEBA DE PILA ENLAZADA")
    mi_pila = PilaEnlazada()
    mi_pila.push(100)
    mi_pila.push(200)
    print("Tope:", mi_pila.peek())
    print("Sacando del tope:", mi_pila.pop())
    
    print(" PRUEBA DE PARÉNTESIS")
    prueba_txt = "{[a + b] * (c - d)}"
    print(f"¿La expresión '{prueba_txt}' está bien?", verificar_parentesis(prueba_txt))
    
    print("PRUEBA DE NOTACIÓN POSTFIJA")
    operacion = "3 4 + 5 *"
    print(f"Resultado de '{operacion}':", evaluar_postfija(operacion))
    
    print("SIMULADOR DE COLA DE IMPRESIÓN")
    impresora = Cola()
    impresora.enqueue("documento_1.pdf")
    impresora.enqueue("trabajo_final.docx")
    
    while not impresora.is_empty():
        print("Imprimiendo documento:", impresora.dequeue())