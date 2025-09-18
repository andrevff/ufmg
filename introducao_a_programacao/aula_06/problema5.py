data = input()

partes_data = data.split("/")

dia = partes_data[0]
mes = partes_data[1]
ano = partes_data[2]

nova_data = f"{mes}/{dia}/{ano}"

print(nova_data)
