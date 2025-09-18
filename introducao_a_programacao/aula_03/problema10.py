def estacionamento(hora_entrada, minuto_entrada, hora_saida, minuto_saida):
    tempo_total = ((hora_saida * 60) + minuto_saida) - ((hora_entrada * 60) + minuto_entrada)

    if tempo_total % 60 != 0:
        tempo_total += 60 - (tempo_total % 60)
    if tempo_total == 0:
        tempo_total = 24 * 60
    if tempo_total < 0:
        tempo_total += 24 * 60
    
    if  (tempo_total / 60) <= 2:
        return tempo_total / 60
    elif (tempo_total / 60) >= 3 and (tempo_total / 60) <= 4:
        return (tempo_total / 60) * 1.40
    elif (tempo_total / 60) > 4:
        return (tempo_total / 60) * 2
    
hora_entrada = int(input())
minuto_entrada = int(input())
hora_saida = int(input())
minuto_saida = int(input())

print(estacionamento(hora_entrada, minuto_entrada, hora_saida, minuto_saida))