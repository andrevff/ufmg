n = int(input("Digite um inteiro: "))

print(f"Tabuada de {n}: ")

if n >= 1 and n <= 10:
    for i in range(1, 11):
        print(f"{n} X {i} = {n * i}")