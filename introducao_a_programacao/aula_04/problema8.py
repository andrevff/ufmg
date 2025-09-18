def quantidade_pares(inicio, fim):
    pares = 0
    if inicio <= fim:
        for i in range(inicio, fim + 1):
            if i % 2 == 0:
                pares += 1
    return pares