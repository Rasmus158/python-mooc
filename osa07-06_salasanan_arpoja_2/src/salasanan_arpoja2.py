from random import sample
from string import *

def luo_hyva_salasana(luku: int, numero: bool, erikoismerkki: bool):
    while True:
        erik_merkit = "!?=+-()#"
        testi = sample(ascii_lowercase + digits + erik_merkit , luku)
        onko_numero = False
        onko_merkki = False
        for merkki in testi:
            
                
            if merkki in digits:
                    onko_numero = True

            if merkki in erik_merkit:
                    onko_merkki = True

        if onko_numero == numero and onko_merkki == erikoismerkki:
            for merkki in testi:
                if merkki in ascii_lowercase:
                    return "".join(testi)

                

 




if __name__=="__main__":
    salasana = luo_hyva_salasana(8, True, True)
    print(salasana)