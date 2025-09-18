inteiros = []
pares = []
impares = []

for i in range(5):
    inteiro = int(input())
    inteiros.append(inteiro)

    if inteiro % 2 == 0:
        pares.append(inteiro)
    else:
        impares.append(inteiro)

print(inteiros)
print(pares)
print(impares)