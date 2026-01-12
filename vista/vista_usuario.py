"Vista: vista_usuario"
"Descripción: Representa la interacción con el usuario y menú"

class VistaUsuario:
    def __init__(self, solicitar_datos):
        self.solicitar_datos = solicitar_datos  # Función para solicitar datos al usuario
        

#Definición de las propiedades de las figuras geométricas
def mostrar_menu():
    """Muestra el menú principal del programa""" 
    
# Imprime las opciones disponibles del menú
    print("Seleccione la figura geométrica para calcular su área:")
    print("1. Cuadrado")
    print("2. Triángulo")
    print("3. Círculo")
    print("4. Salir")

""" Calcula el área y perímetro de un rectángulo""" 
            # Imprime encabezado para la sección del rectángulo
def mostrar_encabezado_rectangulo():
    print("Cálculo de área y perímetro de un rectángulo")   
    print("---------------------------------------------")  

    while True:
        try:
            opcion = int(input("Seleccione una opción (1-4): "))
            
            # Validamos que la opción esté en el rango permitido
            if 1 <= opcion <= 4:
                return opcion
            else:
                print("Error: Por favor seleccione una opción entre 1 y 4.")
                
        except ValueError:
            print("Error: Por favor ingrese un número entero válido.")
            