v0 = float(input("Digite o valor da velocidade inicial: "))
a = float(input("Digite o valor da aceleração: "))
t = float(input("Digite o valor do tempo: "))

v = v0 + a * t
s = v0 * t + (a * t**2) / 2

print("Velocidade final: %.2f" % v)
print("Distância percorrida: %.2f" % s)