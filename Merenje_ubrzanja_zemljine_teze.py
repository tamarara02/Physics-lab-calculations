import math
l11 = float(input('l11 je u m '))
l12 = float(input('l12 je u m '))
l13 = float(input('l13 je u m '))
l14 = float(input('l14 je u m '))
l15 = float(input('l15 je u m '))
l21 = float(input('l21 je u m '))
l22 = float(input('l22 je u m '))
l23 = float(input('l23 je u m '))
l24 = float(input('l24 je u m '))
l25 = float(input('l25 je u m '))
ls1 = (l11 + l21) / 2
ls2 = (l12 + l22) / 2
ls3 = (l13 + l23) / 2
ls4 = (l14 + l24) / 2
ls5 = (l15 + l25) / 2
print('ls1 u metrima iznosi: ', ls1)
print('ls2 u metrima iznosi: ', ls2)
print('ls3 u metrima iznosi: ', ls3)
print('ls4 u metrima iznosi: ', ls4)
print('ls5 u metrima iznosi: ', ls5)
ls1k = ls1**2
ls2k = ls2**2
ls3k = ls3**2
ls4k = ls4**2
ls5k = ls5**2
print('ls1 na kvadrat u metrima iznosi: ', ls1k)
print('ls2 na kvadrat u metrima iznosi: ', ls2k)
print('ls3 na kvadrat u metrima iznosi: ', ls3k)
print('ls4 na kvadrat u metrima iznosi: ', ls4k)
print('ls5 na kvadrat u metrima iznosi: ', ls5k)
tu1 = float(input('Uneti tu1 u sekundama: '))
tu2 = float(input('Uneti tu2 u sekundama: '))
tu3 = float(input('Uneti tu3 u sekundama: '))
tu4 = float(input('Uneti tu4 u sekundama: '))
tu5 = float(input('Uneti tu5 u sekundama: '))
T1 = tu1 / 30
T2 = tu2 / 30
T3 = tu3 / 30
T4 = tu4 / 30
T5 = tu5 / 30
print('T1 u sekundama iznosi: ', T1)
print('T2 u sekundama iznosi: ', T2)
print('T3 u sekundama iznosi: ', T3)
print('T4 u sekundama iznosi: ', T4)
print('T5 u sekundama iznosi: ', T5)
T1 = T1**2
T2 = T2**2
T3 = T3**2
T4 = T4**2
T5 = T5**2
print('T1 na kvadrat u sekundama iznosi: ', T1)
print('T2 na kvadrat u sekundama iznosi: ', T2)
print('T3 na kvadrat u sekundama iznosi: ', T3)
print('T4 na kvadrat u sekundama iznosi: ', T4)
print('T5 na kvadrat u sekundama iznosi: ', T5)
a = ((T1 * ls1) + (T2 * ls2) + (T3 * ls3) + (T4 * ls4) + (T5 * ls5)) / (ls1k + ls2k + ls3k + ls4k + ls5k)
print('Koeficijent pravca optimalne prave a je: {}s2/m'.format(a))
g = (4 * (math.pi**2)) / a
print('Ubrzanje zemljine teze je: {}m/s2'.format(g))
gbg = 9.8060226
Er = ((g - gbg) / gbg) * 100
print('Relativno odstupanje merenja Er u procentima iznosi: {}%'.format(Er))
Ea = g - gbg
print('Apsolutno odstupanje merenja Ea (skloniti minus ukoliko se dobije negativan broj) iznosi: {}m/s2'.format(Ea))
print('Konacan rezultat iznosi: ({} +- {})'.format(g, Ea))
input('Press enter to exit;')