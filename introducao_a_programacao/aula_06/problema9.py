divisor = int(input("Digite o divisor: "))

numero = 0
dividendos = []

while numero >= 0:
    numero = int(input("Digite um inteiro: "))
    
    if numero >= 0 and numero % divisor == 0:
        dividendos.append(numero)

print(f"Resultado: {dividendos}")

