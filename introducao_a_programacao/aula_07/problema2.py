maior_palavra = ""
maior_tamanho = 0

with open("texto.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        palavras = linha.split()
        for palavra in palavras:
            if len(palavra) > maior_tamanho:
                maior_tamanho = len(palavra)
                maior_palavra = palavra

print(maior_palavra)
print(maior_tamanho)