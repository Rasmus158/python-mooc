# tee ratkaisu tänne
# Muista import-lause:
from datetime import date
def vuodet_listaan(paivamaarat: list):
    uusi_lista = []
    for kohta in paivamaarat:
        uusi_lista.append(kohta.year)
        uusi_lista.sort()
    return uusi_lista



if __name__=="__main__":
    paiva1 = date(2019, 2, 3)
    paiva2 = date(2006, 10, 10)
    paiva3 = date(1993, 5, 9)

    vuodet = vuodet_listaan([paiva1, paiva2, paiva3])
    print(vuodet) 