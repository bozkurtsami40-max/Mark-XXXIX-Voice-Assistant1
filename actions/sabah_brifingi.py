import requests

def brifing_baslat():
    print(">>> [SİSTEM] Truncgil ağına bağlanılıyor (BIST 100 Ekleniyor)...")
    sonuclar = []
    
    try:
        r = requests.get("https://finans.truncgil.com/today.json", timeout=10)
        veri = r.json()
        
        # Gelen veri ister İngilizce ister Türkçe olsun her türlü fiyatı cımbızlayan radar
        def bul(anahtarlar):
            for a in anahtarlar:
                if a in veri:
                    # Borsa verilerinde "Satış" dışında kelimeler kullanılabileceği için ihtimalleri artırdık
                    for alt_anahtar in ["Satış", "Selling", "satis", "satis_fiyati", "Değer", "Fiyat", "Alış"]:
                        if alt_anahtar in veri[a]:
                            return veri[a][alt_anahtar]
            return "Okunamadı"
        
        # Etiket adları sitede değişse bile tüm ihtimalleri arar
        gram_altin = bul(["Gram Altın", "gram-altin", "altin"])
        dolar      = bul(["USD", "Dolar", "dolar"])
        gumus      = bul(["Gümüş", "gumus", "Gümüş (Gram)"])
        # BIST 100 için radar kelimeleri
        bist100    = bul(["BIST 100", "bist-100", "BIST100", "XU100", "BIST"])
        
        sonuclar.append(f"Gram Altın: {gram_altin} TL")
        sonuclar.append(f"Dolar: {dolar} TL")
        sonuclar.append(f"Gümüş: {gumus} TL")
        sonuclar.append(f"BIST 100 Endeksi: {bist100}")
        
    except Exception as e:
        print(f">>> [HATA] Veri çekilemedi: {e}")
        sonuclar = ["Verilere ulaşılamadı."]

    rapor = " | ".join(sonuclar)
    
    # Gerçek testi burada siyah ekranda göreceğiz
    print(f">>> [CANLI PİYASA]: {rapor}")
    
    return (f"SİSTEM NOTU: Anlık güncel piyasa verileri şunlardır: {rapor}. "
            f"ASLA hafızandan uydurma. SADECE bu rakamları kullanarak havalı bir sabah brifingi ver.")