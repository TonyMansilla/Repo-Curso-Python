

with open("archivos\\texto_de_gaston.txt", "w", encoding="UTF-8") as archivo:
    
    # sobreescribimos el archivo con el nuevo texto
    archivo.write("Hola, este es un nuevo texto creado por Gaston")
    
    archivo.writelines(["\n", "Esta es la segunda linea del nuevo texto",
                        "\n", "Esta es la tercera linea del nuevo texto"])






