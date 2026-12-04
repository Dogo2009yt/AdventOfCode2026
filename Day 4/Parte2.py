def main():
    dati = prendiDati()
    stringa = ""
    for dato in dati:
        stringa += "".join(dato)
    print(instruzioni(stringa))

def instruzioni(dati):
    for p in range(1,len(dati)+1):
        pList = [None for i in range(p)]
        for i in range(len(dati)):
            conflitto = False
            if dati[i] == "?":
                pass
            elif not pList[i%p]: 
                pList[i%p] = dati[i]
            elif pList[i%p] != dati[i]:
                conflitto = True
                break
        if not conflitto: return p

def prendiDati():
    with open("data.txt") as f:
        dati = f.read().split("\n")
    for riga in dati:
        rigaSeparata =[]
        for c in riga:
            rigaSeparata.append(c)
        i = dati.index(riga)
        dati[i] = rigaSeparata

    return dati


main()