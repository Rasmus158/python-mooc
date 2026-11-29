# tee ratkaisu tänne




from random import choice
from string import *

def luo_salasana(luku: int):
    testi = sample(ascii_lowercase, luku)
    return "".join(testi)



if __name__=="__main__":
    salasana = luo_salasana(8)
    print(salasana)