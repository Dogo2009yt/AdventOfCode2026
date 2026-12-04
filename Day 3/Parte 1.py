def main():
    dati  = prendiDati()
    coordinateAlberi = assegnaXY(dati)
    trovato = 0
    for nAlbero in range(len(coordinateAlberi)-1):
        for Albero2 in range(nAlbero+1, len(coordinateAlberi)-1):
            p1,p2 = False,False
            if coordinateAlberi[Albero2][1] == coordinateAlberi[nAlbero][1]:
                distanza = coordinateAlberi[Albero2][0] - coordinateAlberi[nAlbero][0]
                for i in range(len(coordinateAlberi)-1):
                    if coordinateAlberi[i][1] == coordinateAlberi[nAlbero][1] + distanza and coordinateAlberi[i][0] == coordinateAlberi[nAlbero][0]:
                        p1 = True
                        break
                for i in range(len(coordinateAlberi)):
                    if coordinateAlberi[i][1] == (coordinateAlberi[nAlbero][1] + distanza) and coordinateAlberi[i][0] == (coordinateAlberi[nAlbero][0] + distanza):
                        p2 = True
                        break
                if p1 == True and p2 == True:
                    trovato += 1
    print(trovato)
            
                
        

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

def assegnaXY(dati):
    coordinate = []
    for y in range(len(dati)):
        for x in range(len(dati[y])):
            if dati[y][x] == "#":
                coordinate.append([x,y])
    return coordinate
        

main()  