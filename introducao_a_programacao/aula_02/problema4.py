salario = float(input("Digite o valor do salário: "))
aumento = 0

if salario <= 280:
    aumento = salario * 0.2
elif salario > 280 and salario <= 700:
    aumento = salario * 0.15
elif salario > 700 and salario <= 1500:
    aumento = salario * 0.1
elif salario > 1500:
    aumento = salario * 0.05

novo_salario = salario + aumento

print(f"Valor do aumento: {aumento:.2f}")
print(f"Novo salário: {novo_salario:.2f}")