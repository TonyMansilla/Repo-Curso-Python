
#Son datos que adentro tienen datos simples o datos compuestos pero que podemos agruparlos

# La "lista" se puede modificar
lista = ["Gaston Mansilla","Soy Gaston",True,1.79]

# La "tupla" no se puede modificar
tupla = ("Gaston Mansilla","Soy Gaston",True,1.79) 

# Esto es valido
lista[3] = "Crack"

#Esto no es valido (esta comentado)
#tupla[3]= "Crack"


# Creando un conjunto (set) (No tienen un orden fijo, pueden intercambiar lugares y no se acceede a elementos por indice y no almacena datos duplicados)

conjunto = {"Gaston Mansilla","Soy Gaston",True,1.79,"Soy Gaston"} 

#print(conjunto) comentado

#print(conjunto[3]) no puede acceder al elemento

# Creando un diccionario (dict) (La estrucura es 'key : value' y separamos con comas)

diccionario = {
    'nombre' : "Gaston Mansilla",
    'canal' : "Tomahawk",
    'esta_emocionado' : True,
    'altura' : 1.79,
    'dato_duplicado' : "Gaston Mansilla"    
 }  

print(diccionario['altura'])

