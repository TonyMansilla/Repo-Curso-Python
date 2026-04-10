
archivo_sin_leer = open("archivos\\texto_de_gaston.txt",encoding="UTF-8")


# leer archivo completo
#archivo = archivo_sin_leer.read()

# leer linea por linea
#lineas = archivo_sin_leer.readlines()

# leer una sola linea
linea = archivo_sin_leer.readline() # lee la primera linea del archivo, luego la segunda, etc. cada vez que se llama a readline() se lee la siguiente linea del archivo. O si quiero leer caracteres los pongo en (2) para leear las que quiera

# una vez usado, hay que cerrar el archivo
archivo_sin_leer.close()

print(linea)
