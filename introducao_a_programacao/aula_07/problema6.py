maior_media = 0
menor_media = 100

with open("notas.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        palavras = linha.split()
        nome = palavras[0]
        notas = list(map(float, palavras[-4:]))
        media = sum(notas) / 4

        if media > maior_media:
            maior_media = media
        if media < menor_media:
            menor_media = media

print(maior_media)
print(menor_media)