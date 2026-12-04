def prendiDati():
    with open("dati.txt") as f:
        dati = f.read()
    return dati

dati = prendiDati()
codice = [lettera for lettera in dati]
sequenza = ["r", "o", "y", "g", "b", "v"] * 1000000
ultimo = 1
distanza = 0

for istruzione in codice:
    for l in range(ultimo, len(sequenza)):
        if sequenza[l] == istruzione:
            distanza += (l - ultimo +1)
            ultimo = l+1
            break

print(distanza)