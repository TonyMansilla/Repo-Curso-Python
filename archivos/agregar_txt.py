

with open("archivos\\texto_de_gaston.txt", "a", encoding="UTF-8") as archivo:
    
    #usando un bucle para agregar varaia lineas al archivo
    archivo.write("\n")
    for i in range(6):
        # agregando lineas al archivo con el metodo write
        archivo.write(f"\nEsta es la linea numero {i+1} agregada al archivo")
