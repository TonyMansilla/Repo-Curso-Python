
# Funciones Lambda crean funciones anónimas, es decir, sin un nombre específico. Se utilizan para crear funciones pequeñas y de una sola línea.

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

multiplicar_por_dos = lambda x : x * 2

# Ejemplo de uso

#print(multiplicar_por_dos(5))


# Creando funcion comun que diga si es par o no
#def es_par(num):
#    if (num % 2 == 1): #Si pongo 0 el numero es par, si pongo 1 el numero es impar
#        return True


# Usando filter con una funcion comun
#numeros_pares = filter(es_par, numeros)



# Creando la misma función de arriba pero con una función lambda
numeros_pares = filter(lambda numero: numero % 2 == 0, numeros) # La función lambda toma un número y devuelve True si es par (es decir, si el número dividido por 2 tiene un residuo de 0) y False en caso contrario. El resultado de filter será un iterador que contiene solo los números pares de la lista original.
print(list(numeros_pares))


