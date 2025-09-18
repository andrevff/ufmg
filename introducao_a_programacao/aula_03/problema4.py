def calcula_valor(preco_litro, litros, tipo):

    desconto = 0

    if tipo == "a":
        if litros <= 20:
            desconto = 0.03
        elif litros > 20:
            desconto = 0.05
    elif tipo == "b":
        if litros <= 20:
            desconto = 0.04
        elif litros > 20:
            desconto = 0.06

    valor_final = preco_litro * litros - (preco_litro * litros * desconto)

    return valor_final