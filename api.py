import sqlite3
from datetime import datetime
from flask import Flask, request, render_template_string

app = Flask(__name__)

def veritabani_hazirla():
    conn = sqlite3.connect('fintel_kayitlar.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS sorgular
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  musteri_adi TEXT, 
                  skor INTEGER, 
                  karar TEXT, 
                  tarih TEXT)''')
    conn.commit()
    conn.close()

veritabani_hazirla()

class FinTelSkor:
    def __init__(self, hat_yasi, gecikme, segment, oto_odeme, lokasyon):
        self.hat_yasi = int(hat_yasi)
        self.gecikme = int(gecikme)
        self.segment = str(segment).lower()
        self.oto_odeme = str(oto_odeme).lower() == "true"
        self.lokasyon = int(lokasyon)
        self.taban_skor = 300

    def skor_hesapla(self):
        skor = self.taban_skor
        if self.oto_odeme and self.gecikme == 0: skor += 250
        elif self.gecikme == 0: skor += 150
        elif self.gecikme > 30: skor -= 200
            
        if self.segment == "premium": skor += 150
        elif self.segment == "orta": skor += 80
            
        if self.lokasyon > 80: skor += 100
        elif self.lokasyon < 40: skor -= 50
            
        if self.hat_yasi > 48: skor += 100
            
        return max(0, min(skor, 1000))

HTML_SABLON = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>FinTel Kurumsal Platform</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
    <nav class="navbar navbar-dark bg-dark mb-4">
        <div class="container">
            <a class="navbar-brand" href="/">🚀 FinTel - Alternatif Skorlama Platformu</a>
            <a class="btn btn-outline-light" href="/raporlar">Geçmiş Raporlar</a>
        </div>
    </nav>

    <div class="container">
        {{ icerik | safe }}
    </div>
</body>
</html>
"""


@app.route('/', methods=['GET'])
def ana_sayfa():
    form_icerik = """
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card shadow">
                <div class="card-header bg-primary text-white">Yeni Müşteri Sorgusu</div>
                <div class="card-body">
                    <form action="/hesapla" method="GET">
                        <div class="mb-3">
                            <label>Müşteri Adı Soyadı:</label>
                            <input type="text" name="musteri_adi" class="form-control" placeholder="Örn: Ayşe Yılmaz" required>
                        </div>
                        <div class="mb-3">
                            <label>Hat Yaşı (Ay):</label>
                            <input type="number" name="hat_yasi" class="form-control" value="24" required>
                        </div>
                        <div class="mb-3">
                            <label>Ortalama Gecikme (Gün):</label>
                            <input type="number" name="gecikme" class="form-control" value="0" required>
                        </div>
                        <div class="mb-3">
                            <label>Cihaz Segmenti:</label>
                            <select name="segment" class="form-select">
                                <option value="premium">Premium (Son Model)</option>
                                <option value="orta" selected>Orta Segment</option>
                                <option value="giris">Giriş Seviyesi</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label>Otomatik Ödeme:</label>
                            <select name="oto_odeme" class="form-select">
                                <option value="true">Var</option>
                                <option value="false">Yok</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label>Lokasyon İstikrarı (%0-100):</label>
                            <input type="number" name="lokasyon" class="form-control" value="85" required>
                        </div>
                        <button type="submit" class="btn btn-success w-100">Güven Skorunu Hesapla</button>
                    </form>
                </div>
            </div>
        </div>
    </div>
    """
    return render_template_string(HTML_SABLON, icerik=form_icerik)

@app.route('/hesapla', methods=['GET'])
def hesapla():
    ad = request.args.get('musteri_adi')
    skor_motoru = FinTelSkor(request.args.get('hat_yasi'), request.args.get('gecikme'), 
                             request.args.get('segment'), request.args.get('oto_odeme'), request.args.get('lokasyon'))
    
    hesaplanan_skor = skor_motoru.skor_hesapla()
    karar = "ONAYLANDI (Düşük Risk)" if hesaplanan_skor > 600 else "REDDEDİLDİ (Yüksek Risk)"
    renk = "success" if hesaplanan_skor > 600 else "danger"
    tarih = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect('fintel_kayitlar.db')
    c = conn.cursor()
    c.execute("INSERT INTO sorgular (musteri_adi, skor, karar, tarih) VALUES (?, ?, ?, ?)", 
              (ad, hesaplanan_skor, karar, tarih))
    conn.commit()
    conn.close()

    sonuc_icerik = f"""
    <div class="alert alert-{renk} text-center shadow-sm">
        <h2>{ad} isimli müşterinin skoru: <strong>{hesaplanan_skor}</strong></h2>
        <h4>Sistem Kararı: {karar}</h4>
        <hr>
        <a href="/" class="btn btn-primary mt-2">Yeni Sorgu Yap</a>
        <a href="/raporlar" class="btn btn-secondary mt-2">Raporlara Git</a>
    </div>
    """
    return render_template_string(HTML_SABLON, icerik=sonuc_icerik)

@app.route('/raporlar', methods=['GET'])
def raporlar():
    conn = sqlite3.connect('fintel_kayitlar.db')
    c = conn.cursor()
    c.execute("SELECT musteri_adi, skor, karar, tarih FROM sorgular ORDER BY id DESC")
    kayitlar = c.fetchall()
    conn.close()

    tablo_satirlari = ""
    for kayit in kayitlar:
        tablo_satirlari += f"<tr><td>{kayit[0]}</td><td>{kayit[1]}</td><td>{kayit[2]}</td><td>{kayit[3]}</td></tr>"

    rapor_icerik = f"""
    <div class="card shadow">
        <div class="card-header bg-dark text-white">Geçmiş Müşteri Sorgulamaları (Veritabanı Kayıtları)</div>
        <div class="card-body">
            <table class="table table-striped table-hover">
                <thead><tr><th>Müşteri Adı</th><th>Skor</th><th>Karar</th><th>Sorgu Tarihi</th></tr></thead>
                <tbody>{tablo_satirlari}</tbody>
            </table>
        </div>
    </div>
    """
    return render_template_string(HTML_SABLON, icerik=rapor_icerik)

if __name__ == '__main__':
    app.run(debug=True, port=5000)