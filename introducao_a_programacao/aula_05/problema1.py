nome_completo = input()

nome_dividido = nome_completo.split()
sobrenome = nome_dividido[-1]
restante = " ".join(nome_dividido[:-1])

print(f"Nome formatado: {sobrenome}, {restante}")