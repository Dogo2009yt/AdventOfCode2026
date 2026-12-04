def prediDati():
    with open("dati.txt") as f:
        dati = f.read().strip().split("\n")
    return dati

dati = prediDati()
numeri = {} #Numero: qta

for dato in dati:
    dato = int(dato)
    if dato in numeri:
        qta = int(numeri.get(dato))
        numeri[dato] = qta + 1
    else:
        numeri[dato] = 1

massimi = []
for i in range(3):
    maxx = int(dati[0])
    for n,v in numeri.items():
        if v > numeri[maxx]:
            maxx = n
    massimi.append(maxx)
    numeri.pop(maxx)

print(massimi[0] * massimi[1] * massimi[2])