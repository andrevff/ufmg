valor_reais = float(input("Digite um valor em reais: "))
cotacao_dolar = float(input("Digite a cotação do dolar: "))

valor_dolares = valor_reais / cotacao_dolar

print(f"Valor em dolar: {valor_dolares:.2f}")