def main():
    dati = prendiDati()
    numero = instruzioni(dati)
    print(numero)


def instruzioni(dati):
    nIstruzioni = 0
    for riga in dati:
        for p in range(1,len(riga)+1):
            resti = []
            for i in range(len(riga)):
                resti.append(i%p)
            uguali = []
            for resto in range(len(resti)):
                for a in range(resto+1, len(resti)):
                    if resto == a:
                        continue
                    if resti[resto] == resti[a]:
                        uguali.append([resto, a])
            eUguale = []
            for uguale in uguali:
                if riga[uguale[0]] == riga[uguale[1] ]or riga[uguale[0]]== "?" or riga[uguale[1]] == "?":
                    eUguale.append(True)
                else:
                    eUguale.append(False)
            si = True
            for b in eUguale:
                if not b: si = False
            if si:
                nIstruzioni += p
                break
            
    return nIstruzioni
        



def prendiDati():
    with open("dati.txt") as f:
        dati = f.read().split("\n")
    for riga in dati:
        rigaSeparata =[]
        for c in riga:
            rigaSeparata.append(c)
        i = dati.index(riga)
        dati[i] = rigaSeparata

    return dati


main()