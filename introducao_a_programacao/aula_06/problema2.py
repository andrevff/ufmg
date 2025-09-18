distancias = []

for i in range(5):
    distancia = float(input())
    distancias.append(distancia)

distancias.sort()
distancias.pop()
distancias.pop(0)

media = sum(distancias) / len(distancias)

print(f"Média: {media:.2f}")