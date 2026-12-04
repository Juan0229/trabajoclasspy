def duplica(lista):
    for i in range(len(lista)):
        lista[i] = lista[i] * 2

if __name__ == "__main__":
    numeros = [1, 2, 3]
    print("Lista original:", numeros)
    duplica(numeros)
    print("Lista duplicada:", numeros)
