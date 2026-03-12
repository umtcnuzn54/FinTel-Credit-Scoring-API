class FinTelSkor:
    def __init__(self, hat_yasi_ay, gecikme_gun, cihaz_segmenti, otomatik_odeme, lokasyon_istikrari):
        self.hat_yasi_ay = hat_yasi_ay
        self.gecikme_gun = gecikme_gun
        self.cihaz_segmenti = cihaz_segmenti.lower()
        self.otomatik_odeme = otomatik_odeme        
        self.lokasyon_istikrari = lokasyon_istikrari
        self.taban_skor = 300 

    def skor_hesapla(self):
        skor = self.taban_skor

        if self.otomatik_odeme and self.gecikme_gun == 0:
            skor += 250
        elif self.gecikme_gun == 0:
            skor += 150
        elif self.gecikme_gun > 30:
            skor -= 200 

        if self.cihaz_segmenti == "premium":
            skor += 150
        elif self.cihaz_segmenti == "orta":
            skor += 80

        if self.lokasyon_istikrari > 80:
            skor += 100
        elif self.lokasyon_istikrari < 40:
            skor -= 50 

        if self.hat_yasi_ay > 48:
            skor += 100

        return max(0, min(skor, 1000))


can = FinTelSkor(hat_yasi_ay=60, gecikme_gun=0, cihaz_segmenti="orta", otomatik_odeme=False, lokasyon_istikrari=90)

burak = FinTelSkor(hat_yasi_ay=12, gecikme_gun=40, cihaz_segmenti="premium", otomatik_odeme=False, lokasyon_istikrari=30)

print(f"Can'ın Güven Skoru: {can.skor_hesapla()} -> (İstikrarlı ve Düzenli)")
print(f"Burak'ın Güven Skoru: {burak.skor_hesapla()} -> (Zengin görünümlü ama düzensiz ödemeci)")