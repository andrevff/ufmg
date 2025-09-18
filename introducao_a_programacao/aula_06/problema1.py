ip = input()
valido = True

partes = ip.split(".")

if len(partes) != 4:
    valido = False
else:
    for parte in partes:
        numero = int(parte)
        if not (0 <= numero <= 255):
            valido = False
            break

if valido:
    print("Válido")
else:
    print("Inválido")