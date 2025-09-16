import math
l = float(input('Duzina zice u metrima: '))
d1 = float(input('Precnik zice d1 u metrima: '))
d2 = float(input('Precnik zice d2 u metrima: '))
d3 = float(input('Precnik zice d3 u metrima: '))
ds = (d1 + d2 + d3) / 3
print('Srednja vrednost precnika zice ds je {}m'.format(ds))
dl1p = float(input('Istezanje dl1 pri povecanju sile je u mm: '))
dl2p = float(input('Istezanje dl2 pri povecanju sile je u mm: '))
dl3p = float(input('Istezanje dl3 pri povecanju sile je u mm: '))
dl4p = float(input('Istezanje dl4 pri povecanju sile je u mm: '))
dl5p = float(input('Istezanje dl5 pri povecanju sile je u mm: '))
dl1m = float(input('Istezanje dl1 pri smanjenju sile je u mm: '))
dl2m = float(input('Istezanje dl2 pri smanjenju sile je u mm: '))
dl3m = float(input('Istezanje dl3 pri smanjenju sile je u mm: '))
dl4m = float(input('Istezanje dl4 pri smanjenju sile je u mm: '))
dl5m = float(input('Istezanje dl5 pri smanjenju sile je u mm: '))
dl1s = (dl1p + dl1m) / 2
dl2s = (dl2p + dl2m) / 2
dl3s = (dl3p + dl3m) / 2
dl4s = (dl4p + dl4m) / 2
dl5s = (dl5p + dl5m) / 2
print('Srednje vrednosti pri istezanju zice u mm iznose redom: {}, {}, {}, {}, {}'.format(dl1s, dl2s, dl3s, dl4s, dl5s))
'''
Promenjena vrednost dls-ova
'''
dl1s /= 1000
dl2s /= 1000
dl3s /= 1000
dl4s /= 1000
dl5s /= 1000
'''
Sve je u metrima
'''
a = ((1 * dl1s) + (2 * dl2s) + (3 * dl3s) + (4 * dl4s) + (5 * dl5s)) / ((1**2) + (2**2) + (3**2) + (4**2) + (5**2))
print('Koeficijent pravca optimalne prave a je: {}m/kg'.format(a))
Ey = (4 * 9.8060226 * l) / (math.pi * (ds**2) * a)
print ('Moduo elasticnosti zice Ey je {}N/m2'.format(Ey))
Ul = float(input('Ui (polovina najmanjeg podeoka na metarskoj traci) u metrima jednak je: '))
ul = Ul / (math.sqrt(3))
print('Merna nesigurnost duzine zice ul je {}m'.format(ul))
Ud = float(input('Ud (polovina najmanjeg podeoka na mikrometarskom zavrtnju) u metrima jednak je: '))
ud = Ud / (math.sqrt(3))
print('Merna nesigurnost precnika zice ud je {}m'.format(ud))
ua = (math.sqrt(((dl1s - (a * 1))**2 + (dl2s - (a * 2))**2 + (dl3s - (a * 3))**2 + (dl4s - (a * 4))**2 + (dl5s - (a * 5))**2) / 3)) * math.sqrt(0.1)
print('Merna nesigurnost optimalne prave ua je {}m/kg'.format(ua))
uey = math.sqrt((ul / l)**2 + (2 * (ud / ds))**2 + (ua / a)**2) * Ey
O = uey / Ey
print('Relativna merna nesigurnost modula elasticnosti uey/Ey je ', O)
Uc = 2 * uey
print('Prosirena merna nesigurnost Uc je {}N/m2'.format(Uc))
print('Konacan rezultat ispisuje: ({} +- {})'.format(Ey, Uc))
input('Press enter to exit;')