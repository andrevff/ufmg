nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))

if nota_1 >= 0 and nota_1 <= 10 and nota_2 >= 0 and nota_2 <= 10:
    media = (nota_1 + nota_2) / 2
    print(f"Média: {media:.2f}")
else:
    print("Nota inválida")