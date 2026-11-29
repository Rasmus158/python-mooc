# tee ratkaisu tänne,


from datetime import datetime
from datetime import timedelta
kansio = input("Tiedosto: ")
aloituspaiva = input("Aloituspäivä: ")
montako_paivaa = int(input("Montako päivää: "))
print("Anna ruutuajat kunakin päivänä minuutteina (TV tietokone mobiililaite):")

oikea_aloituspaiva = datetime.strptime(aloituspaiva, ("%d.%m.%Y"))
minuutit = 0
lista = []
paiva = oikea_aloituspaiva
muuttuva_paiva = oikea_aloituspaiva
for kerta in range(montako_paivaa):
    muuttuva_paiva = oikea_aloituspaiva + timedelta(days=kerta)
    joku = input(f"Ruutuaika {muuttuva_paiva.strftime("%d.%m.%Y")}: ")
    osa = joku.split(" ")
    minuutit += int(osa[0]) + int(osa[1]) + int(osa[2])
    lista.append(f"{muuttuva_paiva.strftime("%d.%m.%Y")}: {osa[0]}/{osa[1]}/{osa[2]}")
print(f"Tiedot tallennettu tiedostoon {kansio}")
with open (kansio, "w") as tiedosto:
    tiedosto.write(f"Ajanjakso: {oikea_aloituspaiva.strftime("%d.%m.%Y")}-{muuttuva_paiva.strftime("%d.%m.%Y")}\n")
    tiedosto.write (f"Yht. minuutteja: {minuutit}\n")
    tiedosto.write (f"Keskim. minuutteja: {minuutit/montako_paivaa}\n")
    for kohta in lista:
        tiedosto.write(f"{kohta}\n")



    
