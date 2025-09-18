palavra = input()

resultado = ""
i = 0

while i < len(palavra):
    if i < len(palavra) - 1 and palavra[i].lower() == palavra[i + 1].lower():
        resultado += palavra[i].upper()
        i += 2
    else:
        resultado += palavra[i]
        i += 1

print(resultado)