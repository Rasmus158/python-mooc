# tee ratkaisu tänne



def tulosta_henkilot(tiedosto: str):
    import json
    with open(tiedosto) as tiedosto:
        data = tiedosto.read()
    kurssit = json.loads(data)
    kayttaja = ""
    
    for kurssi in kurssit:
        laji = kurssi["harrastukset"]
        paranneltu = ", ".join(laji)
        kayttaja = (f"{kurssi["nimi"]} {kurssi["ika"]} vuotta ({paranneltu})")
        print(kayttaja)
        





if __name__=="__main__":
    tulosta_henkilot("tiedosto1.json")



