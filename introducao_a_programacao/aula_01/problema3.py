tempo = int(input("Digite um valor de tempo em segundos: "))

horas = tempo // 3600
segundos_restantes = tempo % 3600
minutos = segundos_restantes // 60
segundos = segundos_restantes % 60

print(f'Valor convertido: {horas} h {minutos} min {segundos} s')