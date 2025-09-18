preco = float(input("Digite o preço do pão: "))

for i in range(1, 51):
    print(f"{i} - R$ {preco * i:.2f}")