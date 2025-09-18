def populacao(n_habitantes_a, taxa_a, n_habitantes_b, taxa_b):
    anos = 0
    while n_habitantes_a <= n_habitantes_b:
        n_habitantes_a += n_habitantes_a * (taxa_a / 100)
        n_habitantes_b += n_habitantes_b * (taxa_b / 100)
        anos += 1
    return anos