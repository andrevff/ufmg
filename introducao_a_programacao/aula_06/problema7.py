def nested_sum(lista):
    soma = 0
    for sublista in lista:
        for numero in sublista:
            soma += numero
    return soma