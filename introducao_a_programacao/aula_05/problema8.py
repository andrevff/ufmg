nome_completo = input("Nome completo do aluno: ")

partes_nome = nome_completo.split()

primeiro_nome = partes_nome[0]
sobrenome = partes_nome[-1]

login = primeiro_nome

for i in range(1, len(partes_nome) - 1):
    login += partes_nome[i][0]

login += sobrenome

print("Login:", login.upper())