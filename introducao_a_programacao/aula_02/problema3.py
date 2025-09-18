idade = int(input("Digite a idade: "))
contribuicao = int(input("Digite o tempo de contribuição: "))
sexo = input("Digite o sexo (M/F): ").upper()

pode_aposentar = "Não pode aposentar"

if sexo == "M":
    if (idade >= 60 and contribuicao >= 35) or idade >= 65:
        pode_aposentar = "Pode aposentar"
elif sexo == "F":
    if (idade >= 55 and contribuicao >= 30) or idade >= 60:
        pode_aposentar = "Pode aposentar"

print(pode_aposentar)