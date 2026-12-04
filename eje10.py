def nombres_con_letra(lista_nombres, letra):
    nombres = []
    for nombre in lista_nombres:
        if nombre.startswith(letra):
            nombres.append(nombre)
    return nombres
if __name__ == "__main__":
    nombres = ["Ana", "Pedro", "Andrea", "Luis", "Alberto", "Maria"]
    letra = "A"
    print("Nombres que empiezan por", letra, ":",
          nombres_con_letra(nombres, letra))
