valor = float(input("Digite o valor do produto: "))
estado = str(input("Digite o estado: ")).upper()

total = 0

if estado == "MG":
    total = valor + (valor * 0.07)
    print(f"Valor final: {total:.2f}")
elif estado == "SP":
    total = valor + (valor * 0.12)
    print(f"Valor final: {total:.2f}")
elif estado == "RJ":
    total = valor + (valor * 0.15)
    print(f"Valor final: {total:.2f}")
elif estado == "MS":
    total = valor + (valor * 0.08)
    print(f"Valor final: {total:.2f}")
else:
    print("Estado inválido")