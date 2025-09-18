def pagamento(valor_hora, horas_trabalhadas):
    salario_bruto = valor_hora * horas_trabalhadas

    if salario_bruto <= 900:
        salario_liquido = salario_bruto
    elif salario_bruto > 900 and salario_bruto <= 1500:
        salario_liquido = salario_bruto - (salario_bruto * 0.05)
    elif salario_bruto > 1500 and salario_bruto <= 2500:
        salario_liquido = salario_bruto - (salario_bruto * 0.10)
    elif salario_bruto > 2500:
        salario_liquido = salario_bruto - (salario_bruto * 0.20)
    
    return salario_liquido