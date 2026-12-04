def perimetro_triangulo(lado1, lado2, lado3):
    perimetro = lado1 + lado2 + lado3
    return perimetro


if __name__ == "__main__":
    lado1 = 3
    lado2 = 4
    lado3 = 5
    print("Perimetro del triangulo:", perimetro_triangulo(lado1, lado2, lado3))
