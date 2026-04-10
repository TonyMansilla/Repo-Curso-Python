
numeros = [4, 7, 1, 14, 55]

# encontrando el numero mayor de la lista
numero_mas_alto = max(numeros)
#print(numero_mas_alto)  # Salida: 55


# encontrando el numero menor de la lista
numero_mas_bajo = min(numeros)
#print(numero_mas_bajo)  # Salida: 1

# redondeando a 6 decimales
numero = round(3.141592653589793, 2)

#print(numero)  # Salida: 3.14

# retorna false -> 0, vacio, None, False // True -> distinto a 0, true, cadena, datos no vacios

resultado_bool = bool(0)  # Salida: False
#resultado_bool = bool("Hola crack") # Salida: True

#print(resultado_bool)

#retorna true, si todos los valores son verdaderos
resultado_all = all([True, True, True])  # Salida: True
#resultado_all = all([[], True, [344,23]])  # Salida: False

# suma todos los valores de un iterable
suma_total = sum(numeros)  # Salida: 81

print(suma_total)

 