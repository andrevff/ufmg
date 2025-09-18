string = input()

for i in range(len(string)):
    if string[i] in "aeiouAEIOU":
        posicao = i
        print(f"{posicao} {string[i]}")