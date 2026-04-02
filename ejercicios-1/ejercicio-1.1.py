# Promedio de duracion Ejercicio A
otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4 
dalto_curso = 1.5


# Duracion de crudos Ejercicio B
crudo_promedio = 5
crudo_dalto = 3.5

# Duracion de crudos Ejercicio C

# Diferencias de duracion

diferencia_con_min = 100 - (dalto_curso / otros_cursos_min * 100)
diferencia_con_max = 100 - (dalto_curso * 1000 // otros_cursos_max / 10)
diferencia_con_promedio = 100 - (dalto_curso / otros_cursos_promedio * 100)

# Calculando el porcentaje de tiempo vacio removido
tiempo_vacio_promedio = 100 - otros_cursos_promedio * 1000 // crudo_promedio / 10
tiempo_vacio_dalto = 100 - dalto_curso * 1000 // crudo_dalto / 10


# Mostrando las diferencias de duracion (Ejercio A)
print("-----------------------------")
print("El curso de Dalto dura: ")
print(f' - un {diferencia_con_min}% menos que el mas rapido')
print(f' - un {diferencia_con_max}% menos que el mas lento')
print(f' - un {diferencia_con_promedio}% menos que el promedio')
print("-----------------------------")

# Mostrando la cantidad de espacios vacios que se remueven (Ejercio B)
print("Un corso promedio elimina: ")
print(f' - un {tiempo_vacio_promedio}% de tiempo vacio')
print(f' - un {tiempo_vacio_dalto}% de tiempo vacio')
print("-----------------------------")

# Mostrando diferencias si los cursos duraan 10 horas
print("Ver 10 horas de: ")
print(f' - este curso equivale a ver {otros_cursos_promedio * 100 // dalto_curso / 10} horas de otros cursos')
print(f' - otros cursos equivale a ver {dalto_curso * 100 // otros_cursos_promedio / 10} horas de este curso')
print("-----------------------------")


