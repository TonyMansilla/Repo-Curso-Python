
# keys() devuelve las claves y tambien sirve para iterar
diccionario = {
    "nombre" : 'Gaston',
    "apellido" : 'Mansilla',
    "dni" : 40463671
}

claves = diccionario.keys()

# get() devuelve el valor de una clave / obtenemos un valor
valor_de_tuvieja = diccionario.get("tuvieja")
print("hola papa, el programa continua")

# clear() elimina todos los elementos del diccionario
#diccionario.clear()

# pop() elimina un elemento del diccionario
diccionario.pop("nombre")

# items() sirve para obtener un elemento dict_items iterable (recorrer el elemento)
diccionario_iterable = diccionario.items()

print(diccionario)