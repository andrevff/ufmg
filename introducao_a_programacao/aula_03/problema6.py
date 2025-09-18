def media(nota1, nota2, nota3, letra):
    if letra == "A":
        return (nota1 + nota2 + nota3) / 3
    elif letra == "P":
        return ((nota1 * 5) + (nota2 * 3) + (nota3 * 2)) / 10
    else:
        return None