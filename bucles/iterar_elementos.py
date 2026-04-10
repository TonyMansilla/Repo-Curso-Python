animales = ["pez","gato","perro","loro"]
numeros = [52,16,14,72]

# Recorriendo la lista animales
for animal in animales:
    print(f'Ahora la variable animal es igual a: {animal}')
print("-------------------")

# Recorriendo la lista numeros y multiplicando cada valor por 10
for numero in numeros:
    resultado = numero * 10
    print(f'La multiplicacion de los numeros x 10 es igual a: {resultado}')
print("-------------------")

# Iterarando dos listas de del mismo tamano al mismo tiempo
for numero,animal in zip(animales,numeros):
    print(f'Recorriendo lista 1: {numero}')
    print(f'Recorriendo lista 2: {animal}')

# Forma no optima de recorrer una lista (no funciona con conjuntos)
#for num in range(len(numeros)):
#    print(numeros[num])

# Forma correcta de recorrer una lista con su indice
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print(f'el indice es: {indice} y el valor es: {valor}')

# Usando el else
for numero in numeros:
    print(f'Ejecutando el ultimo bucle, valor actual: {numero}')
else:
    print('El bucle termino') 

# todo lo anterior funciona exactamente igual para tuplas y conjuntos