"Modelo: figura"
"Descripción: Función para calcular el área de un triángulo dado su base y altura." 

class Figura:
    def __init__(self, tipo, propiedades, area):
        self.propiedades = propiedades   # Diccionario con propiedades de la figura
        self.tipo = tipo   # Tipo de figura ( 'triángulo', 'cuadrado')
        

#definición de la función para calcular el área de un triángulo
def area_triangulo(base, altura):
    return (base * altura) / 2
