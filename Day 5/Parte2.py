def main():
    dati = prendiDati()
    print(dati)
    n = mainLogic(dati)
    print(n)
    

#The input must be one instruction for line
def prendiDati():
    with open("dati.txt") as f:
        dati = f.read().strip(" ").split("\n")
    datas = []
    daScartare = ["[", "]", "k", "t", "s", "p"]
    for riga in dati:
        rigas = []
        for c in riga:
            if c in daScartare:
                datas.append(rigas)
                rigas = []
            elif c == "-" or c == ">":
                pass
            else:
                rigas.append(c)
    data = []
    for riga in range(len(datas)):
        if len(datas[riga]) != 0:
            data.append(datas[riga])
    return data


def mainLogic(data):
    tutti = {0}
    livello = {0}
    while len(livello) != 0:
        livello = un_passo(livello, data)
        livello = livello - tutti
        tutti = tutti.union(livello)
    return sum(tutti)


def calcoli(precedente,indice, data):
    if len(data[indice]) == 2:
        p1,p2 = data[indice][0][0],data[indice][1][0]
        match p1:
            case "/":
                numero = precedente // int(p2)
            case "*":
                numero = precedente * int(p2)
            case _:
                numero = int(str(precedente).replace(p1, p2))
    else:
        match data[indice][0]:
            case "b":
                if len(str(precedente)) == 1:
                    numero = 0
                else: 
                    numero = int(str(precedente)[0:-1])
            case "o":
                numero = oct(precedente)
                numero = int(str(numero)[2:len(numero)])
            case _:
                numero = int(str(precedente) + str(data[indice][0]))
    if numero <= 9999:
        return numero 
    return precedente

def un_passo(numeri, data):
    nuovi = set()
    for numero in numeri:
        for indice in range(len(data)):
            risultato = calcoli(numero, indice, data)   # cosa metti qui?
            nuovi.add(risultato)             # e qui?
    return nuovi

main()