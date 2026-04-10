

diccionario = {
    "nombre": "Gaston",
    "apellido": "Mansilla",
    "edad": 30,
    "ciudad": "Buenos Aires"
}

#for key in diccionario:
#    print(f"{key}: {diccionario[key]}") #devuelve el valor de cada clave    

#for key in diccionario.items(): #devuelve una tupla con la clave y el valor
#    print(key)

print("-------------------")

# Recorriendo el diccionario para obtener las claves
for key in diccionario.items(): #devuelve una tupla con la clave y el valor
    key 
    print(f"La clave es: {key}")

print("-------------------")

# Recorriendo el diccionario con items() para obtener las claves y los valores
for datos in diccionario.items(): #devuelve una tupla con la clave y el valor
    key = datos[0]
    value = datos[1]
    print(f"La clave es: {key} y el valor es: {value}")