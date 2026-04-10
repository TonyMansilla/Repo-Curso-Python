
# Creando una funcion de 3 parametros
def frase(nombre, apellido, adjetivo):
    return f"Hola {nombre} {apellido}, sos un {adjetivo}!" #retorna una frase utilizando los parametros recibidos

# utilizando keyword arguments para llamar a la funcion, lo que permite pasar los argumentos en cualquier orden
frase_resultante = frase(adjetivo = "capo", nombre="Gaston", apellido="Mansilla") #ejecuta la funcion con los parametros indicados y guarda el resultado en una variable
print(frase_resultante)



# Creando la misma funcion con un argumento opcional y un valor por defecto
def frase(nombre, apellido, adjetivo = "capo"):
    return f"Hola {nombre} {apellido}, sos un {adjetivo}!" #retorna una frase utilizando los parametros recibidos, si no se recibe un valor para adjetivo, se utilizara el valor por defecto "capo"

frase_resultante = frase("Gaston", "Mansilla", "genio") #ejecuta la funcion con los parametros indicados, utilizando el valor por defecto para adjetivo, y guarda el resultado en una variable
print(frase_resultante)










