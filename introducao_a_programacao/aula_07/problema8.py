idade = 0

with open("datas.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        dados = linha.split()

        nome = dados[0]
        data_nascimento = dados[1]

        data_split = data_nascimento.split("/")

        dia_nascimento = int(data_split[0])
        mes_nascimento = int(data_split[1])
        ano_nascimento = int(data_split[2])

        if (mes_nascimento < 6) or (mes_nascimento == 6 and dia_nascimento <= 4):
            idade = 2024 - ano_nascimento
        else:
            idade = 2024 - ano_nascimento - 1

        print(f"Nome: {nome}\nIdade: {idade} anos")                