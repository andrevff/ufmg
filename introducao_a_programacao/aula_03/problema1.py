def pagamento(salario_atual):
    if salario_atual <= 280:
        novo_salario = salario_atual * 1.20
    elif salario_atual > 280 and salario_atual <= 700:
        novo_salario = salario_atual * 1.15
    elif salario_atual > 700 and salario_atual <= 1500:
        novo_salario = salario_atual * 1.10
    elif salario_atual > 1500:
        novo_salario = salario_atual * 1.05
    
    return novo_salario