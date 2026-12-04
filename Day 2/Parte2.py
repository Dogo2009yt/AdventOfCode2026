def prendiDati():
    with open("dati.txt") as f:
        dati = f.read()
    return dati

dati = prendiDati()
codice = [lettera for lettera in dati]
sequenza = ["r", "o", "y", "g", "b", "v"]
nuovaSequenza = []
indice = 0

while indice >= -5:
    for i in codice:
        if i == sequenza[indice]:
            nuovaSequenza.append(i)
            codice.pop(codice.index(i))
        if not sequenza[indice] in codice:
            indice -= 1


with open("dati2.txt", "w") as f:
    frase = "".join(nuovaSequenza)
    print(frase)
    f.write(frase)


#Rieseguire poi parte 1