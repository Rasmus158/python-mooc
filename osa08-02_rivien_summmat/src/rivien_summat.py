# tee ratkaisu tänne
def rivien_summat(matriisi: list):
    for kohta in matriisi:
        summa = 0
        for luku in kohta:
            summa += luku
        kohta.append(summa)
            



if __name__=="__main__":
    matriisi = [[1, 2], [3, 4]]
    rivien_summat(matriisi)
    print(matriisi)