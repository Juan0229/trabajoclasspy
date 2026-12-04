
def elementos_comunes(lista1, lista2):
    comunes = []
    for elemento in lista1:
        if elemento in lista2 and elemento not in comunes:
            comunes.append(elemento)
    return comunes
if __name__ == "__main__":
    lista1 = [1, 2, 1]
    lista2 = [2, 3, 2, 4]
    print("Elementos comunes:", elementos_comunes(lista1, lista2))
