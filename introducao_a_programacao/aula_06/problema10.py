from math import sqrt

lista = []

while True:
    numero = int(input("Digite um inteiro: "))

    if numero < 0:
        break

    raiz_quadrada = sqrt(numero)

    if raiz_quadrada == int(raiz_quadrada):
        lista.append(numero)

lista.sort()
print(f"Resultado: {lista}")