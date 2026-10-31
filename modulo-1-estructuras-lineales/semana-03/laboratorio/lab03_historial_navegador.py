"""
Laboratorio 03: Simulador de Historial de Navegador (Pilas)
Estudiante: Karina Giselle Morán Pérez

DECLARACIÓN DE USO DE IA:
Usé ayuda de IA para repasar la lógica de cómo mover 
las páginas entre la pila de atrás y la de adelante, y cómo 
limpiar el historial de adelante al visitar una nueva URL.
Tambien para crear de manera correcta mi lab.
"""

class Nodo:
    def __init__(self, enlace):
        self.enlace = enlace
        self.siguiente = None

 
class PilaEnlazada:
    def __init__(self):
        self.tope = None
        self.cantidad = 0

    def esta_vacia(self):
        return self.tope is None

    def apilar(self, enlace):
        nuevo = Nodo(enlace)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.cantidad += 1

    def desapilar(self):
        if self.esta_vacia():
            return None
        enlace_sacado = self.tope.enlace
        self.tope = self.tope.siguiente
        self.cantidad -= 1
        return enlace_sacado

    def ver_tope(self):
        if self.esta_vacia():
            return None
        return self.tope.enlace


# TAMBIEN ME GUIE DE IA EN ESTA PARTE PARA CREAR BIEN MI SIMULADOR DE NAVEGADOR WEB
class NavegadorWeb:
    def __init__(self):
        self.pila_atras = PilaEnlazada()
        self.pila_adelante = PilaEnlazada()
        self.pagina_actual = "about:blank"

    def visitar(self, nueva_url):
        """Visita una página web nueva."""
        self.pila_atras.apilar(self.pagina_actual)
        self.pagina_actual = nueva_url
        
        # Al visitar una página nueva, el historial de adelante se borra
        while not self.pila_adelante.esta_vacia():
            self.pila_adelante.desapilar()
            
        print(f"Visitando: {self.pagina_actual}")

    def retroceder(self):
        """Vuelve a la página anterior."""
        if self.pila_atras.esta_vacia():
            print("No hay páginas anteriores.")
            return
        self.pila_adelante.apilar(self.pagina_actual)
        self.pagina_actual = self.pila_atras.desapilar()
        print(f"Retrocediendo a: {self.pagina_actual}")

    def avanzar(self):
        """Avanza a la siguiente página."""
        if self.pila_adelante.esta_vacia():
            print("No hay páginas adelante.")
            return

        self.pila_atras.apilar(self.pagina_actual)
        self.pagina_actual = self.pila_adelante.desapilar()
        print(f"Avanzando a: {self.pagina_actual}")

    def mostrar_actual(self):
        print(f"-> Pantalla actual: {self.pagina_actual}")


# PRUEBAS DEL LABORATORIO
if __name__ == "__main__":
    print("SIMULADOR DE HISTORIAL DE NAVEGADOR")
    navegador = NavegadorWeb()
    navegador.mostrar_actual()

    print("Abriendo páginas")
    navegador.visitar("google.com")
    navegador.visitar("github.com")
    navegador.visitar("python.org")

    print("Probando botón Atrás")
    navegador.retroceder()
    navegador.retroceder() 

    print("Probando botón Adelante")
    navegador.avanzar() 

    print("Visitando una nueva página")
    navegador.visitar("stackoverflow.com")
    navegador.avanzar()    