

# creando una funcion que nos devuelva los numeros primos
# entre 0 y el arguemento que pasemos

# forma de encontrar los numeros primos de pytho (IA)
def primos(n):
    primos = []
    for i in range(3, n+1):
        es_primo = True
        for j in range(2, int(i**0.5) + 1):
            if i % j == 0:
                es_primo = False
                break
        if es_primo:
            primos.append(i)
    return primos

print(primos(20))

print("---------------")

# forma de encontrar los numeros primos de DALTO
def es_primo(num):
    for i in range(2,num-1):
        if num % i == 0: return False
    return True

def primos_hasta(num):
    primos = []
    for i in range(3,num+1):
        resultado = es_primo(i)
        if resultado == True: primos.append(i)
    return primos

resultado = primos_hasta(20)
print(resultado)