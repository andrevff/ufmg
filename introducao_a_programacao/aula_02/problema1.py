maior_valor = -float('inf')
menor_valor = float('inf')
divisiveis_por_3 = 0

print("Digite o primeiro numero inteiro:")
n1 = int(input())
if n1 > maior_valor:
    maior_valor = n1
if n1 < menor_valor:
    menor_valor = n1
if n1 % 3 == 0:
    divisiveis_por_3 += 1

print("Digite o segundo numero inteiro:")
n2 = int(input())
if n2 > maior_valor:
    maior_valor = n2
if n2 < menor_valor:
    menor_valor = n2
if n2 % 3 == 0:
    divisiveis_por_3 += 1

print("Digite o terceiro numero inteiro:")
n3 = int(input())
if n3 > maior_valor:
    maior_valor = n3
if n3 < menor_valor:
    menor_valor = n3
if n3 % 3 == 0:
    divisiveis_por_3 += 1

print("Digite o quarto numero inteiro:")
n4 = int(input())
if n4 > maior_valor:
    maior_valor = n4
if n4 < menor_valor:
    menor_valor = n4
if n4 % 3 == 0:
    divisiveis_por_3 += 1

print("Digite o quinto numero inteiro:")
n5 = int(input())
if n5 > maior_valor:
    maior_valor = n5
if n5 < menor_valor:
    menor_valor = n5
if n5 % 3 == 0:
    divisiveis_por_3 += 1

print("Maior:", maior_valor)
print("Menor:", menor_valor)
print("Quantidade divisíveis por 3:", divisiveis_por_3)