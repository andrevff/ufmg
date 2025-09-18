maior_tamanho = 0

with open("texto.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        tamanho_atual = len(linha)
        if tamanho_atual > maior_tamanho:
            maior_tamanho = tamanho_atual
            maior_linha = linha.rstrip("\n")
print(maior_linha)
print(maior_tamanho)
