# tee ratkaisu tänne





from fractions import Fraction
def jaa_palasiksi(maara: int):
    kerrat = 0
    lista = []
    while True:
        laskettu = Fraction(1, maara)
        lista.append(laskettu)
        kerrat += 1
        if kerrat == maara:
            break
    return lista





if __name__=="__main__":
    print(jaa_palasiksi(5))