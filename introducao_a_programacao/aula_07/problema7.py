quantidade_primos = 0

with open("numeros.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        if linha.strip(): 
            numero = int(linha.strip())

            if numero >= 2:
                eh_primo = True
                for i in range(2, int(numero**0.5) + 1):
                    if numero % i == 0:
                        eh_primo = False
                        break
                if eh_primo:
                    quantidade_primos += 1

print(f"Quantidade de primos: {quantidade_primos}")
