from datetime import date


class Kisi:
    def __init__(self, isim, dogum_gunu):
        self.isim = isim
        self.dogum_gunu = dogum_gunu

kisi1 = Kisi("Murat", [23, 1, 2006])
kisi2 = Kisi("Kaan", [29, 10, 2005])

def yas_hesapla(kisi):
    bugun = date.today()
    yas = bugun.year - kisi.dogum_gunu[2]
    if (bugun.month, bugun.day) < (kisi.dogum_gunu[1], kisi.dogum_gunu[0]):
        yas -= 1
    return yas

yas_hesapla(kisi1)
yas_hesapla(kisi2)

print(f"{kisi1.isim}: {yas_hesapla(kisi1)} yaşında")
print(f"{kisi2.isim}: {yas_hesapla(kisi2)} yaşında")

def gun_farki(kisi1, kisi2):
    tarih1 = date(kisi1.dogum_gunu[2], kisi1.dogum_gunu[1], kisi1.dogum_gunu[0])
    tarih2 = date(kisi2.dogum_gunu[2], kisi2.dogum_gunu[1], kisi2.dogum_gunu[0])
    gun_farki = abs((tarih1 - tarih2).days)
    if tarih1 < tarih2:
        print(f"{kisi1.isim}, {kisi2.isim}'dan {gun_farki} gun daha buyuktur.")
    elif tarih2 < tarih1:
        print(f"{kisi2.isim}, {kisi1.isim}'dan {gun_farki} gun daha buyuktur.")
    else:
        print("Aynı gun dogmuslardır")

gun_farki(kisi1, kisi2)






