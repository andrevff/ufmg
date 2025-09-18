with open("notas.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        palavras = linha.split()
        nomes = palavras[0]
        notas = list(map(float, palavras[-4:]))
        media = sum(notas) / 4
        
        if media >= 60:
            print(f"Nome: {nomes} - Média: {media:.2f}")
        
        