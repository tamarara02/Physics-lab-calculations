t=input('Unesi temperaturu (npr. 36.2K, -56R): ')
j=t[-1]
vr=float(t[0:-1])
if j=='F':
    temp=(vr-32)*5/9
elif j=='K':
    temp=(vr-273.15)
elif j=='R':
    temp=(vr-491.67)*5/9
elif j=='C':
    temp=vr
print('Temperatura je {.2f}°C'.format(temp))