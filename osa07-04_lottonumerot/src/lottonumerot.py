# tee ratkaisu tänne



from random import sample
def lottonumerot(maara: int, alaraja: int, ylaraja: int):
    kaikki_luvut = list(range(alaraja, ylaraja))
    rivi = sample(kaikki_luvut, maara)
    rivi.sort()
    return rivi


if __name__=="__main__":
    luvut = lottonumerot(5, 10, 15)
    print (luvut)