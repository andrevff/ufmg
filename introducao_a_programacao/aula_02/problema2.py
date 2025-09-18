v_maxima = float(input("Digite o valor da velocidade máxima: "))
v_registrada = float(input("Digite o valor da velocidade registrada: "))

natureza_infracao = ""

if v_registrada <= v_maxima:
    natureza_infracao = "Sem Infração"
elif v_registrada <= v_maxima * 1.2:
    natureza_infracao = "Infração Média"
elif v_registrada > v_maxima * 1.2 and v_registrada <= v_maxima * 1.5:
    natureza_infracao = "Infração Grave"
elif v_registrada > v_maxima * 1.5:
    natureza_infracao = "Infração Gravíssima"

print(natureza_infracao)