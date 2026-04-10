
# si el modulo estuviera dentro de una carpeta en la misma ruta, se puede importar usando el nombre de la carpeta seguido del nombre del modulo, separado por un punto (.)
#import funciones_buenas.saludar as saludo

# si el modulo estuviera una carpeta atras, se puede importar usando dos puntos (..) para subir un nivel en la jerarquia de carpetas, seguido del nombre del modulo, separado por un punto (.)
import sys

sys.path.append("C:\\Users\\gasto\\Desktop\\Python-Practica\\funciones_buenas") # Agrega la ruta de la carpeta al sys.path para que Python pueda encontrar el módulo saludar
# para que aparezca la ruta mas rapido ponemos print(sys.path) para verificar que la ruta se ha agregado correctamente y podemos modificar la ruta manual si es la carpeta del modulo que queramos usar esta en otro lado

import saludar as saludo


print(saludo.saludar("Camila"))


# usamos la función Saludar_1 del modulo_saludar para saludar a Camila
#print(saludo.Saludar_1("Camila"))

