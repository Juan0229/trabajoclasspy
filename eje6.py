
def minimo_maximo(lista):
    minimo = lista[0]
    maximo = lista[0]
    for numero in lista:
        if numero < minimo:
            minimo = numero
        if numero > maximo:
            maximo = numero
    return minimo, maximo
if __name__ == "__main__":
    numeros = [5, 2, 9, 1, 7, 3]
    minimo, maximo = minimo_maximo(numeros)
    print("Minimo:", minimo)
    print("Maximo:", maximo)
