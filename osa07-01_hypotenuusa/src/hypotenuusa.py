# tee ratkaisu tänne







from math import *
def hypotenuusa(kateetti1: float, kateetti2: float):
    hypotenuusa = sqrt(kateetti1**2+kateetti2**2)
    return hypotenuusa



if __name__=="__main__":
    print(hypotenuusa(3,4))
    print(hypotenuusa(5,12))
    print(hypotenuusa(1,1))