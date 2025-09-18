dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))
ano = int(input("Digite o ano: "))

if (dia >= 1 and dia <= 31) and (mes >= 1 and mes <= 12):
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        if mes == 2 and dia > 29:
            print("Data inválida")
        elif (mes in [4, 6, 9, 11]) and dia > 30:
            print("Data inválida")
        else:
            print("Data válida")
    elif (mes == 2 and dia > 28):
        print("Data inválida")
    elif (mes in [4, 6, 9, 11]) and dia > 30:
        print("Data inválida")
    else:
        print("Data válida")