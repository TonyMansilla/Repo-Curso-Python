
# importando un modulo y asignandole el nombre "m_saludar"
# import modulo_saludar as m_saludar

# desde ese modulo, importamos dos funciones, y les camnbiamos el nombre
from modulo_saludar import Saludar_1 as saludar_usuario, Saludar_2 as saludo_programador

# podemos importar todas las funciones de un modulo usando el asterisco (*), pero no es recomendable ya que puede generar confusiones y errores si hay funciones con el mismo nombre en diferentes modulos
# from modulo_saludar import *

# creamos las variables con los saludos usando las funciones importadas
saludo_1 = saludar_usuario("Camila")
saludo_2 = saludo_programador("Gaston")


# mostramos los saludos
print(saludo_1) 
print(saludo_2)