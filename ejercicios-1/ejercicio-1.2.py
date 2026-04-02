# Le pedimos al usuario que nos diga una frase (o varias)
frase = input("Decime una frase y te calculo cuanto tardarias si tuvieras que decirla: ")

# Creamos una lista con todas las palabras de la frase (se separan cada vez que haya un espacio en blanco)
palabras_separadas = frase.split(" ")

# Usamos len() para ver la cantidad de elemntos que hay en la lista
cantidad_de_palabras = len(palabras_separadas)

# En caso de que tarde mas de un minuto en decirlo, le decimes que pare un poco
if cantidad_de_palabras > 120:
    print("Para flaco, tampoco te pedi un testamento")

# Calculamos cuanto tardaria en decir las palabras y se lo decimos
print(f'Dijiste {cantidad_de_palabras} palabras, y tardarias {cantidad_de_palabras/2} segundos en decirlo')
print(f'Dalto lo diria en {cantidad_de_palabras * 100 // 2 * 0.7 / 100} segundos')










