
# crear 2 listas, 1 con nombres y otra con apellidos
nombres = ["Gaston","Lucas","Camila","Manuela","Juan"]
apellidos = ["Mansilla","Segura","Fraga","Herlizcka","Perez"]

# Ahora registrar esta informacion en un TXT de forma optima

with open("archivos_problemas_resueltos\\nombres_y_apellidos.txt","w") as arch:
    arch.writelines("Los datos son: \n\n")
    [arch.writelines(f"Nombre: {n}\nApellido: {a}\n-------------\n") for n,a in zip(nombres,apellidos)]
