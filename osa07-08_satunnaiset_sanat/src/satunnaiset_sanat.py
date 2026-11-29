# tee ratkaisu tänne

from random import shuffle
def sanat(n: int, alku: str):
    listani = []
    oikeat = []
    laskuri = 0
    with open ("sanat.txt") as tiedosto:
        for rivi in tiedosto:
            valmis_rivi = rivi.strip()
            listani.append(valmis_rivi)
        shuffle(listani)
        for sana in listani:
            if sana.startswith(alku):
                oikeat.append(sana)
                if len(oikeat) == n:
                    return oikeat
    raise ValueError
        

                



if __name__=="__main__":
    lista = sanat(3, "ca")
    for sana in lista:
        print(sana)