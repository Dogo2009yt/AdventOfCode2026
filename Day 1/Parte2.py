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

minimi = []
for i in range(3):
    minn = int(dati[0])
    for n,v in numeri.items():
        if v < numeri[minn]:
            minn = n
    minimi.append(minn)
    numeri.pop(minn)

print(minimi[0] * minimi[1] * minimi[2])