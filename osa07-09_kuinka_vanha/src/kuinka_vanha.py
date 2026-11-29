# tee ratkaisu tänn

from datetime import datetime, timedelta
paiva = int(input("Päivä: "))
kuukausi = int(input("Kuukausi: "))
vuosi = int(input("Vuosi: "))
kayttaja = datetime(vuosi, kuukausi, paiva)
verrattava = datetime(1999, 12, 31)
tulos = verrattava - kayttaja
if kayttaja > verrattava:
    print("Et ollut syntynyt, kun vuosituhat vaihtui.")
else:
    print(f"Olit {tulos.days} päivää vanha, kun vuosituhat vaihtui.")