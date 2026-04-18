import pandas as pd

# usando la funcion read_csv de pandas para leer un archivo csv
 # df es un DataFrame, una estructura de datos de pandas que es similar a una tabla de base de datos o una hoja de cálculo de Excel
df = pd.read_csv("archivos\\datos.csv")
df2 = pd.read_csv("archivos\\datos.csv")


# obteniendo los datos de la columna "Nombre" del DataFrame
nombres = df["nombre"]

# ordenando el dataframe por la edad (por defecto, el orden es ascendente)
df_ordenado_ascendente = df.sort_values("edad")

# ordenando el dataframe por la edad en orden descendente
df_ordenado_descendente = df.sort_values("edad", ascending=False)

#print(df_ordenado_ascendente)
#print(df_ordenado_descendente)

# Concatenando dos DataFrames
df_concatenado = pd.concat([df, df2])

# accediendo a las primeras 3 filas con head()
primer_fila = df.head(3)

# accediendo a las últimas 3 filas con tail()
ultima_fila = df.tail(3) 

# accediendo a la cantidad de filas y columnas con shape()
filas_totales,columnas_totales = df.shape

# obteniendo data estadistica del dataframe
df_info = df.describe()

# accediendo a un elemento especifico del df con iloc[] (edad)
elemento_especifico_iloc = df.iloc[2,2]

# accediendo a un elemento especifico del df con loc[] (edad)
elemento_especifico_loc = df.loc[:,"apellido"] #fila 2 

# accediendo a todas las filas de una columna
apellidos = df.iloc[:,1]

# accediendo a la fila 3 con loc (lo mismo que iloc)
fila_3_loc = df.loc[2,:]

# accediendo a la fila 3 con iloc (lo mismo que loc)
fila_3_iloc = df.iloc[2,:]

# accediendo a filas con edad mayor a 30
mayor_que_30 = df.loc[df["edad"]>=28,:]

print(mayor_que_30)

#cadena = "0123456789"
#print(cadena[1:6]) # imprime los caracteres desde el índice 0 hasta el índice 4 (5 no incluido)






