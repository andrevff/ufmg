quantidade_palindromos = 0

with open("frases.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        frase = linha.strip()  
        frase_limpa = frase.replace(" ", "").lower()  

        if frase_limpa == frase_limpa[::-1]:
            quantidade_palindromos += 1

print(f"Quantidade de palíndromos: {quantidade_palindromos}")