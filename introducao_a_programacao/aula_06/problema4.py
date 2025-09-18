temperaturas = []

for temperatura in range(12):
    temp = float(input())
    temperaturas.append(temp)

media = sum(temperaturas) / len(temperaturas)

print(f"Média: {media:.2f}")

for i in range(len(temperaturas)):
    if temperaturas[i] > media:
        print(f"{temperaturas[i]:.0f}")