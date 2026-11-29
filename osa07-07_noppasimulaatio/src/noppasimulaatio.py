# tee ratkaisu tänne


from random import choice
def heita(noppa: str):
    if noppa == "A":
        A = (3,3,3,3,3,6)
        vastaus_a = choice(A)
        return vastaus_a
    if noppa == "B":
        B = (2,2,2,5,5,5)
        vastaus_b = choice(B)
        return vastaus_b        
    if noppa == "C":
        C = (1,4,4,4,4,4)
        vastaus_c = choice(C)
        return vastaus_c

def pelaa(noppa1: str, noppa2: str, kertaa: int):
    A = (3,3,3,3,3,6)
    B = (2,2,2,5,5,5)
    C = (1,4,4,4,4,4)
    voitto1 = 0
    voitto2 = 0
    tasuri = 0
    laskuri = 0
    while True:
        if noppa1 == "A":
            valmis1 = choice(A)
        if noppa1 == "B":
            valmis1 = choice(B)
        if noppa1 == "C":
            valmis1 = choice(C)
        if noppa2 == "A":
            valmis2 = choice(A)
        if noppa2 == "B":
            valmis2 = choice(B)
        if noppa2 == "C":
            valmis2 = choice(C)
            
        if valmis1 > valmis2:
            voitto1 += 1
        if valmis1 < valmis2:
            voitto2 += 1
        if valmis1 == valmis2:
            tasuri += 1
        laskuri += 1
        if laskuri == kertaa:
            return (voitto1, voitto2, tasuri)
            break
        



if __name__=="__main__":
    tulos = pelaa("A", "C", 10)
    print(tulos)
    tulos = pelaa("B", "B", 10)
    print(tulos)