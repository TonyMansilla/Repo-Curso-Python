import csv

with open("archivos\\datos.csv") as archivo:
    reader = csv.reader(archivo)
    for row in reader:
        print(row)


# esta forma de leer csv no es tan buena, ya que no nos da la posibilidad de acceder a los datos por su nombre, sino por su posición, lo cual puede ser confuso y propenso a errores. Es mejor usar pandas para leer csv, ya que nos permite acceder a los datos por su nombre y nos da muchas más funcionalidades para manipular los datos.
