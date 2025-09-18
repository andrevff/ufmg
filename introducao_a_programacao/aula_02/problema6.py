custo = float(input("Digite o custo de fábrica: "))
total = 0

if custo <= 12000:
    total = custo + custo * 0.05
elif custo > 12000 and custo <= 25000:
    total = custo + (custo * 0.10) + (custo * 0.15)
elif custo > 25000:
    total = custo + (custo * 0.15) + (custo * 0.20)

print(f"Custo total: {total:.2f}")