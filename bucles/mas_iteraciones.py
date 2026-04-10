
# Creando las listas de frutas
frutas = ["manzana", "banana", "ciruela", "kiwi", "durazno","naranja", "pera"]
cadena = "Hola Gaston"
numeros = [2,5,8,10,126]

# Evitando que se coma una fruta que no le gusta usando "continue"
for fruta in frutas:
    if fruta == "kiwi" or fruta == "durazno" or fruta == "ciruela":
        continue
    print(f'me voy a comer una {fruta}')

print("-------------------")

#Evitar que el bucle se ejecute usando "break" (el else al final no se ejecuta tampoco por el break)
for fruta in frutas:
    print(f'me voy a comer una {fruta}')
    if fruta == "kiwi":
        break
else:
    print("El bucle termino")

print("-------------------")

# Recorer una cadena de texto

for letra in cadena:
    print(letra)

# for en una varias lineas de codigos (no optimo)
numeros_duplicados = list()
for numero in numeros:
    numeros_duplicados.append(numero * 2)
print(numeros_duplicados)   

# for en una linea de codigo (optimo)
numeros_duplicados = [x ** 2 for x in numeros]
print(numeros_duplicados)





