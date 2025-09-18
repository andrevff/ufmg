palavra = input("Digite uma palavra: ")
chave = int(input("Digite o valor da chave: "))

resultado = ""

for letra in palavra:
    codigo_ascii = ord(letra)
    codigo_normalizado = codigo_ascii - ord('a')
    
    codigo_rotacionado = (codigo_normalizado + chave) % 26

    novo_codigo_ascii = codigo_rotacionado + ord('a')

    nova_letra = chr(novo_codigo_ascii)

    resultado += nova_letra

print("Resultado:", resultado)