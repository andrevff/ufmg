total = 0
data = input("Digite a data: ")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        dados = linha.split()

        id_compra = dados[0]
        data_compra = dados[1]
        valor = float(dados[2])

        if data_compra == data:
            total += valor

print(f"Total: {total:.2f}")