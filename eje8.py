
def cadena_mas_larga(lista):
    mas_larga = lista[0]
    for cadena in lista:
        if len(cadena) > len(mas_larga):
            mas_larga = cadena
    return mas_larga
if __name__ == "__main__":
    nombres = ["Pepe", "Juan", "Maria", "Ana"]
    print("Cadena mas larga:", cadena_mas_larga(nombres))
