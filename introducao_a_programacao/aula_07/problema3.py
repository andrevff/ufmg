n = int(input("Digite um inteiro: "))

with open("texto.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        palavras = linha.split()
        for palavra in palavras:
            if len(palavra) >= n:
                print(palavra)