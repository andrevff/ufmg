from math import sqrt

v = []
soma = 0

for i in range(10):
    valor = int(input())
    v.append(valor)
    soma += valor

m = soma / len(v)

soma_quadrados_dif = 0

for elemento in v:
    soma_quadrados_dif += (elemento - m) ** 2

desvio_padrao = sqrt(soma_quadrados_dif / (len(v) - 1))

print(f"Desvio padrão: {desvio_padrao:.2f}")