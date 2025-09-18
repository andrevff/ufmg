n = int(input("Digite um inteiro n: "))

if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print("Não é primo")
            break
    else:
        print("É primo")
else:
    print("Não é primo")