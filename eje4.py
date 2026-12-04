
def producto_lista(lista):
    producto = 1
    for numero in lista:
        producto = producto * numero
    return producto

if __name__ == "__main__":
    numeros = [2, 3, 4]
    print("Producto de los numeros:", producto_lista(numeros))
