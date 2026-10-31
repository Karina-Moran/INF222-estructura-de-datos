"""
Laboratorio 04: Referencias y Aliasing en Python

DECLARACIÓN DE USO DE IA:
Aqui use el apoyo de IA para repasar la diferencia conceptual entre 
la asignación de variables mutables (aliasing) y el uso de copias 
con id(), ya que no tenia conocimiento.
"""

def experimentar_aliasing():
    print("1. EXPERIMENTO DE IDENTIDAD Y ALIASING")
    
    
    notas_originales = [85, 90, 78]
    print(f"Lista original: {notas_originales} | ID: {id(notas_originales)}")

    # aqui no se crea una copia, crea un alias
    alias_notas = notas_originales
    print(f"Alias creado. ¿Apunta al mismo objeto? {alias_notas is notas_originales}")


    alias_notas.append(95)
    print(f"Tras modificar el alias, la original queda: {notas_originales}")


def experimentar_copia_correcta():
    print("2. CÓMO COPIAR CORRECTAMENTE")
    
    original = [10, 20, 30]
    # creamos un objeto nuevo en memoria
    copia_real = original.copy()
    
    print(f"Original ID: {id(original)}")
    print(f"Copia real ID:  {id(copia_real)}")
    print(f"¿Son el mismo objeto? {original is copia_real}")

    # Aqui debemos ver si la original no se altera
    copia_real.append(40)
    print(f"Original intacta: {original}")
    print(f"Copia modificada: {copia_real}")


if __name__ == "__main__":
    print("INICIANDO PRUEBAS DE MEMORIA Y REFERENCIAS")
    experimentar_aliasing()
    experimentar_copia_correcta()