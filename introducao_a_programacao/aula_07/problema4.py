from datetime import datetime

with open("datas.txt", "r", encoding="utf-8") as arquivo:
    datas = arquivo.read().splitlines()

data_recente = None

for data in datas:
    dia, mes, ano = map(int, data.split("/"))
    atual = (ano, mes, dia) 

    if data_recente is None or atual > data_recente:
        data_recente = atual
        mais_recente_str = data

# Imprime a data mais recente
print(mais_recente_str)