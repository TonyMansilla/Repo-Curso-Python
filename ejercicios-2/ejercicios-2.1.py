
# Falto el profesor y los pibes van a armar la clase.
# Pedir el nombre y la edad de los compañeros que vinieron hoy a clase


# funcion para obtener al asistente y al profesor segun la edad
def obtener_compañeros(cantidad_compañeros):
    
    # Creando la lista con los compañeros
    compañeros = []
    
    # ejecutando un for (bucle) para pedir informacion de cada compañero
    for i in range(cantidad_compañeros):
        nombre = input("Ingrese el nombre del compañero: ")
        edad = int(input("Ingrese la edad del compañero: "))
        compañero = (nombre,edad)
        
        # agregando la informacion a la lista de compañeros
        compañeros.append(compañero)
    
    # ordenando de menor a mayor segun su edad
    compañeros.sort(key=lambda x:x[1]) # Ordena la lista de compañeros por edad, utilizando una función lambda como clave de ordenamiento. La función lambda toma un compañero (que es una tupla) y devuelve su edad (el segundo elemento de la tupla) para que la lista se ordene en función de las edades.
    
    # compañeros[x] devuelve una tuplca con (nombre,edad) y despues accdedemos al nombre
    # para defini al asistente y al profesor
    asistente = compañeros[0][0] # Obtiene el nombre del compañero más joven, que es el primer elemento de la lista ordenada (compañeros[0]) y luego accede al primer elemento de esa tupla (compañeros[0][0]) para obtener el nombre.
    profesor = compañeros[-1][0] # Obtiene el nombre del compañero más viejo, que es el último elemento de la lista ordenada (compañeros[-1]) y luego accede al primer elemento de esa tupla (compañeros[-1][0]) para obtener el nombre.
    
    # retorna una tupla con el asistente y el profesor
    return asistente, profesor

# desempaquetando la tupla que retorna la funcion obtener_compañeros
asistente, profesor = obtener_compañeros(5)

# mostrando el resultado
print(f"El profesor es: {profesor} y el asistente es: {asistente}")