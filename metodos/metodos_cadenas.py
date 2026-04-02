cadena1 = "Hola soy Gaston Hola"
cadena2 = "Bienvenido crack"
cadena3 = "123124235324"
cadena4 = "Abcde"
cadena5 = "Hola,Maquina,Soy,Gaston,Mansilla,"

# Convierte a mayusculas
mayusc = cadena1.upper()

# Convierte a minusculas
minusc = cadena1.lower()

# Primera letra en mayuscula
primera_letra_mayusc = cadena1.capitalize()

# Buscamos una cadena en otra cadena si no hay coincidencia devuelve -1
busqueda_find = cadena1.find("G")

# Buscamos una cadena en otra cadena, si no hay concidencias lanza un excepcion
busqueda_index = cadena1.index("G")

# Si es numerico, devolvemos truee, sino devolvemos false
es_numerico = cadena3.isnumeric()

# Si es alfanumerico devolvemos true, sino devolvemos false
es_alfanumerico = cadena4.isalpha()

# Contamos las coincidencias de una cadena, dentro de otra cadena, devuelve la cantidad de coincidencias
contar_coincidencias = cadena1.count("Hola")

# Contamos cuantos caracteres tiene una cadena
contar_caracteres = len(cadena1)

# Verificamos si una cadena empieza con otra cadena dada, is es asi devuelve true
empieza_con = cadena1.startswith("Ho")

# Verificamos si una cadena termina con otra cadena dada, is es asi devuelve true
termina_con = cadena1.endswith("la")

# Reemplaza un pedazo de la cadena dada, por otra dada
cadena_nueva = cadena5.replace(","," ")
cadena_nueva2 = cadena_nueva.capitalize()

# Separar cadenas con la cadena que le pasemos
cadena_separada = cadena5.split(",")



print(cadena_separada)