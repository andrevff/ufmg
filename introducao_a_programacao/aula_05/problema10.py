string1 = input("Digite a primeira palavra: ")
string2 = input("Digite a segunda palavra: ")

combinacao = ""
tamanho_minimo = min(len(string1), len(string2))

# Alterna as letras até o tamanho da menor string
for i in range(tamanho_minimo):
    combinacao += string1[i]
    combinacao += string2[i]

# Adiciona o restante da string mais longa, se houver
combinacao += string1[tamanho_minimo:]
combinacao += string2[tamanho_minimo:]

print("Combinação:", combinacao)