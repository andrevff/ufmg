def verifica_triangulo(x, y, z):
    if (x + y > z) and (x + z > y) and (y + z > x):
        return True
    else:
        return False
    
def tipo_triangulo(x, y, z):
    if (x == y == z):
        return "Equilátero"
    elif (x == y) or (x == z) or (y == z):
        return "Isósceles"
    elif (x != y != z):
        return "Escaleno"