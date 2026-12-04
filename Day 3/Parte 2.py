def main():
    dati  = prendiDati()
    coordinateAlberi = assegnaXY(dati)
    trovato = 0
    for albero1 in range(len(coordinateAlberi)):
        for albero2 in range(albero1+1, len(coordinateAlberi)):
            p1, p2 = False, False
            a = coordinateAlberi[albero2][0] - coordinateAlberi[albero1][0]
            b = coordinateAlberi[albero2][1] - coordinateAlberi[albero1][1]
            for albero in range(len(coordinateAlberi)):
                if coordinateAlberi[albero][0] == coordinateAlberi[albero2][0]-b and coordinateAlberi[albero][1] == coordinateAlberi[albero2][1]+a :
                    p1 = True
                if coordinateAlberi[albero][0] == coordinateAlberi[albero1][0]-b and coordinateAlberi[albero][1] == coordinateAlberi[albero1][1]+a :
                    p2 = True
            if p1 == True and p2 == True:
                trovato += 1
                     
    print(trovato/2)
            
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