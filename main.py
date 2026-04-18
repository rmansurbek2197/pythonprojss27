class SozTeskari:
    def __init__(self, matn):
        self.matn = matn

    def soz_teskari(self):
        sozlar = self.matn.split()
        teskari_sozlar = []
        for soz in sozlar:
            teskari_soz = ''
            for i in range(len(soz) - 1, -1, -1):
                teskari_soz += soz[i]
            teskari_sozlar.append(teskari_soz)
        return teskari_sozlar

    defmatn_teskari(self):
        return ' '.join(self.soz_teskari())

def asosiy():
    matn = "Bu bir misol matn bu sozlar teskari chiqadi"
    soz_teskari = SozTeskari(matn)
    print("Asl matn: ", matn)
    print("Sozlar teskari: ", soz_teskari.soz_teskari())
    print("Butun matn teskari: ", soz_teskari.matn_teskari())

def soz_teskari_qaytar(matn):
    soz_teskari_obj = SozTeskari(matn)
    return soz_teskari_obj.matn_teskari()

def boshqa_matn_teskari():
    boshqa_matn = "Boshqa misol matn"
    print("Boshqa asl matn: ", boshqa_matn)
    print("Boshqa sozlar teskari: ", SozTeskari(boshqa_matn).soz_teskari())
    print("Boshqa butun matn teskari: ", SozTeskari(boshqa_matn).matn_teskari())

def yana_bir_matn_teskari():
    yana_bir_matn = "Yana bir misol matn bu sozlar"
    print("Yana bir asl matn: ", yana_bir_matn)
    print("Yana bir sozlar teskari: ", SozTeskari(yana_bir_matn).soz_teskari())
    print("Yana bir butun matn teskari: ", SozTeskari(yana_bir_matn).matn_teskari())

asosiy()
boshqa_matn_teskari()
yana_bir_matn_teskari()
soz_teskari_qaytar("Sozlar teskari chiqaruvchi dastur")