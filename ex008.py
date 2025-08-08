n = float(input('Digite a metragem: '))
cm = n*100
mm = n*1000
km = n/1000
hm = n/100
dam = n/10
dm = n*10

print('\n Em Metros: {}\n Em Centímetros: {}\n Em Milímetros: {}\n Em KM: {}\n Em Hectômetros: {}\n Em Decâmetros: {}\n Em Decímetros: {}\n'.format(n, cm, mm, km, hm, dam, dm))
