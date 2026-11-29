# tee ratkaisu tänne



from string import *
def jaa_merkkeihin(merkkijono: str):
    kohta1 = ""
    kohta2 = ""
    kohta3 = ""
    for kirjain in merkkijono:
        if kirjain in ascii_letters:
            kohta1 += kirjain
        elif kirjain in punctuation:
            kohta2 += kirjain
        else:
            kohta3 += kirjain
    return(kohta1, kohta2, kohta3)








if __name__=="__main__":
    osat = jaa_merkkeihin("Tämä on testi!!! Toimiiko, mitä?")
    print(osat[0])
    print(osat[1])
    print(osat[2])