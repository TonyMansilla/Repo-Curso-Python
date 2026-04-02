# Creando diccionarios con dict()
diccionario = dict(nombre="Gaston",apellido="Mansilla")

# Las listas no pueden ser claves y usamos frozenset para meter conjuntos
diccionario = {frozenset(["Gaston","Crack"]):"maquina"}


# Creando diccionarios con fromkeys() valor por defecto: none

diccionario = dict.fromkeys(["nombre","apellido"])

# Creando diccionarios con fromkeys() cambiando el valor por defecto a "maquina"
diccionario = dict.fromkeys(["nombre","apellido"],"maquina")


print(diccionario)