
# Forma NO OPTIMA de sumar valores, ya que se tendria que crear una funcion para cada cantidad de numeros a sumar
#def suma(lista):
#    numeros_sumados = 0
#    for numero in lista:
#        numeros_sumados = numeros_sumados + numero
#    return numeros_sumados

#resultado = suma([5,3,9,10,20,3]) # Esto generará un error porque la función suma solo acepta 2 argumentos

#print(resultado)



# Forma OPTIMA de sumar valores, usando *args para aceptar una cantidad indeterminada de argumentos y 

def suma_total(numeros):
    return sum([*numeros])

resultado = suma_total([5,3,9,10,20,3]) # Esto no generará un error porque la función suma_total acepta una cantidad indeterminada de argumentos

# Lo mismo que arriba pero utilizando el operador * como parametro de la funcion (*args)

def suma(nombre,*numeros): # El asterisco antes del nombre del parametro indica que se pueden pasar una cantidad indeterminada de argumentos, y estos se almacenaran en una tupla con el nombre indicado
    return f'Hola {nombre}, la suma de los numeros es: {sum(numeros)}' # La función sum() es una función built-in que suma todos los elementos de un iterable, en este caso la tupla de numeros
resultado_2 = suma("Gaston",5,3,9,10,20,3) # Esto no generará un error porque la función suma acepta una cantidad indeterminada de argumentos  

print(resultado)
print(resultado_2)







