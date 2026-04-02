
# Creando una lista con list()
lista = list (("Hola","Gaston",34,54,65,True)) #ejemplo

# Devuelve la cantidad de elementos de la lista
cantidad_elementos = len(lista)

# Agregando un elemento a la lista
lista.append("Crack") #lo agrega al final

# agregando un elemento a la lista 
lista.insert(2,"toma vieja") #agrega la palabra en el elemento numero 2 (despues de Gaston)

# agregando varios elemtnos a la lista
lista.extend((False,2027))

# eliminando un elemento de la lista (por su indice)
lista.pop(0) # el 0 es "Hola"

lista.pop(-1) #-1 elimina el ultimo elemento de la lista, -2 el anteulitmo y asi sucesivamente

# removiendo un elemento de la lista por su valor
lista.remove("toma vieja")

# ordenando la lista de forma ascendente (si usamos el parametro 'reverse=True' lo ordena en reversa, descendente)
#lista.sort() #para usar este comando hay que eliminar todos los textos anterior de las lineas   

# invirtiendo los elemntos de la lista
lista.reverse()

#eliminando todos los elementos de la listsa
#lista.clear()

#verificando si un elemento se encuentra en la lista
elemento_encontrado = lista.index(54)

print(elemento_encontrado)
#print(dir(lista)) #tira todo lo que podemos hacer con una lista/tupla

#con una Tupla solo podemos usar la funcion (count) contar cuantos elementos tiene y usar la funcion (index) para buscar elementos