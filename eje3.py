
def media_numeros(lista):
    suma = 0
    for numero in lista:
        suma = suma + numero
    media = suma / len(lista)
    return media
if __name__ == "__main__":
    numeros = [10, 20, 30, 40, 50]
    print("Media de los numeros:", media_numeros(numeros))
