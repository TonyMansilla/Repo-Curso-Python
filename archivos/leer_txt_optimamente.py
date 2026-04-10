# abriendo el archivo con with open
with open("archivos\\texto_de_gaston.txt", encoding="UTF-8") as archivo:
    
    # leer el archivo linea por linea
    contenido = archivo.read()
    
    # mostramos el achivo
    print(contenido)

# no es necesario cerrar el archivo, con with open se cierra automaticamente