"""
Laboratorio 06: Listas Circulares y Problema de Josefo

DECLARACIÓN DE USO DE IA:
Usé GEMINI y Chatgpt para estructurar la lógica de recorrido controlado y para saber sobre
la simulación del problema de Josefo
"""

class NodoCircular:
    """Representa un elemento dentro de la lista circular."""
    def __init__(self, valor):
        self.valor = valor 
        self.siguiente = None 


class ListaCircularJosefo:
    """Implementación de Lista Circular para resolver el Problema de Josefo."""
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        """Verifica si la lista circular no tiene elementos."""
        return self.cabeza is None

    def agregar_participante(self, valor):
        """Agrega un nodo manteniendo la estructura circular."""
        nuevo = NodoCircular(valor)
        if self.esta_vacia():
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza 
        else:
            actual = self.cabeza
            while actual.siguiente != self.cabeza:
                actual = actual.siguiente
            actual.siguiente = nuevo
            nuevo.siguiente = self.cabeza

    def mostrar_circulo(self, limite=10):
        """Muestra los elementos del círculo de forma controlada para evitar bucles infinitos."""
        if self.esta_vacia():
            print("El círculo está vacío.")
            return

        actual = self.cabeza
        elementos = []
        
        while True:
            elementos.append(str(actual.valor))
            actual = actual.siguiente
            if actual == self.cabeza or len(elementos) >= limite:
                break
                
        print(" ↺ ".join(elementos) + " ↺ (vuelve al inicio)")

    def resolver_josefo(self, k):
        """Simula la eliminación de cada k-ésima persona hasta que queda una sola."""
        if self.esta_vacia():
            return None

        actual = self.cabeza
        anterior = None

        while True:
            fin = self.cabeza
            while fin.siguiente != self.cabeza:
                fin = fin.siguiente
            anterior = fin
            break

        print(f" INICIANDO EL JUEGO DE JOSEFO (paso k = {k})")
        

        while actual.siguiente != actual:
            for _ in range(k - 1):
                anterior = actual
                actual = actual.siguiente

            print(f"Eliminado: {actual.valor}")
            
            anterior.siguiente = actual.siguiente
            actual = anterior.siguiente  # El siguiente turno empieza desde el que sigue

            # Si eliminamos la cabeza, actualizamos la referencia de la cabeza
            if actual == self.cabeza and anterior.siguiente == self.cabeza:
                # Caso especial si quedan pocos
                pass
            
        # El sobreviviente es el único nodo que apunta a sí mismo
        self.cabeza = actual
        print(f"¡El sobreviviente final es: {actual.valor}!")
        return actual.valor


if __name__ == "__main__":
    print("PRUEBAS DEL LABORATORIO 06: LISTA CIRCULAR Y JOSEFO")
    
    # Creamos el círculo con 7 participantes
    circulo_personas = ListaCircularJosefo()
    
    participantes = ["Participante_1", "Participante_2", "Participante_3", 
                     "Participante_4", "Participante_5", "Participante_6", "Participante_7"]
    
    for persona in participantes:
        circulo_personas.agregar_participante(persona)
        
    print("Estado inicial del círculo:")
    circulo_personas.mostrar_circulo()
    
    # Resolvemos el problema contando de 3 en 3 (k = 3)
    circulo_personas.resolver_josefo(k=3)

    #Es una simulación en círculo donde vas contando $k$ pasos.
    # A la persona que le cae ese número se le elimina saltando su referencia en memoria, y el ciclo vuelve 
    # a arrancar de inmediato desde el siguiente participante. Esto se repite una y otra vez hasta que solo queda un único sobreviviente

#DIAGRAMA ASCII Lista simple:
#  [1] → [2] → [3] → None

#Lista circular:
 # [1] → [2] → [3] ─┐
   #↑________________┘

#Lista circular con nodo cabeza (C = centinela):
  #[C] → [1] → [2] → [3] ─┐
   #↑_______________________┘