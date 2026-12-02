# tee ratkaisu tänne
def vaihda_koko(merkkijono: str):
    import string
    palautettava_sana = ""
    isot = string.ascii_uppercase + "ÖÅÄ"
    pienet = string.ascii_lowercase + "öäå"
    for kirjain in merkkijono:
        if kirjain in isot:
            palautettava_sana += kirjain.lower()
        elif kirjain in pienet:
            palautettava_sana += kirjain.upper()
        else:
            palautettava_sana += kirjain    
    return palautettava_sana

def puolita(merkkijono: str):
    pituus = len(merkkijono)
    leikkaus = pituus // 2
    eka_puoli = merkkijono[:leikkaus]
    toka_puoli = merkkijono[leikkaus:]
    return (eka_puoli, toka_puoli)


def poista_erikoismerkit(merkkijono: str):
    import string
    palautettava_sana = ""
    isot = string.ascii_uppercase + "ÖÅÄ"
    pienet = string.ascii_lowercase + "öäå"
    numerot = "1234567890"
    for kirjain in merkkijono:
        if kirjain in isot:
            palautettava_sana += kirjain
        elif kirjain in pienet:
            palautettava_sana += kirjain
        elif kirjain in numerot:
            palautettava_sana += kirjain
        elif kirjain == " ":
            palautettava_sana += kirjain
    return palautettava_sana
