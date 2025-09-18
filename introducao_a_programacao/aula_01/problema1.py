# -*- coding: utf-8 -*-

pi = 3.1415
raio = float(input("Digite o valor do raio: "))

perimetro = 2 * pi * raio
area = pi * raio**2
volume = 4 * pi * (raio**3) / 3

print("Perímetro: %.2f" % perimetro)
print("Área: %.2f" % area)
print("Volume: %.2f" % volume)