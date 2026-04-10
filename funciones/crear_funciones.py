

# Creando una funcion simple para saludar a una persona 
#def saludar():
#    print("Hola rey, ¿Cómo estás?")

# ejecutando la función simple
#saludar()

# crear una funcion que tenga parametros
def saludar(nombre,sexo):
        sexo =sexo.lower()
        if (sexo == "mujer"):
            adjetivo = "reina"
        elif (sexo == "hombre"):
            adjetivo = "rey"
        else:
            adjetivo = "amigue"
            
        print(f"Hola {nombre}, mi {adjetivo} ¿Cómo estás?")


saludar("Camila", "muJER")
saludar("Gaston", "HOMBRE")
saludar("francisco", "no binario")

# Crear una función que retorne multiples valores
def crear_contrasena_random(num):
    chars = "abcdefghij" #crear caracteres aleatorios
    num_entero = str(num) #convertir el numero a string para poder acceder a cada digito
    num = int(num_entero[0]) #tomar el primer digito del numero para usarlo como indice en la cadena de caracteres
    c1 = num - 2 #restar 2 al numero para obtener el indice del primer caracter
    c2 = num # usar el numero como indice para obtener el segundo caracter 
    c3 = num - 5 #restar 5 al numero para obtener el indice del tercer caracter
    contrasena = f"{chars[c1]}{chars[c2]}{chars[c3]}{num*2}" #crear la contrasena concatenando los caracteres obtenidos y el numero repetido dos veces
    return(contrasena,num) #retornar la contrasena generada

# desempaquetar la funcion
password,primer_numero = crear_contrasena_random(8) #ejecutar la función y guardar el resultado en una variable


# mostrando los resultados obtenidos y los datos utilizados para obtenerlos
print(f"Tu nueva contrasena es: {password}") #crear una frase que incluya la contrasena generada usando f-string
print(f"El numero utilizado para crearla fue: {primer_numero}") 
