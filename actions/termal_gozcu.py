import subprocess
import time
import threading
import pyttsx3
import wmi

def sesli_uyari(metin):
    """Jarvis'in oyun esnasında anlık olarak konuşmasını sağlar."""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        # Varsa Türkçe sesi seçmeye çalışır
        for voice in voices:
            if "TR" in voice.id or "Turkish" in voice.lang:
                engine.setProperty('voice', voice.id)
                break
        engine.setProperty('rate', 175) # Konuşma hızı
        engine.say(metin)
        engine.runAndWait()
    except Exception:
        pass

def get_gpu_temp():
    """NVIDIA ekran kartı sıcaklığını güvenli yoldan çeker."""
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader,nounits"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )
        return int(result.stdout.strip())
    except Exception:
        return None

def get_cpu_temp():
    """İşlemci sıcaklığını Windows WMI servislerinden çeker."""
    try:
        w = wmi.WMI(namespace="root\\wmi")
        temperature_infos = w.MSAcpi_ThermalZoneTemperature()
        if temperature_infos:
            # WMI sıcaklığı Kelvin * 10 olarak verir. Celsius'a çeviriyoruz.
            current_temp = (temperature_infos[0].CurrentTemperature - 2732) / 10
            return int(current_temp)
    except Exception:
        pass
    return None

def termal_takip_dongusu():
    """Sıcaklıkları sürekli izleyen sonsuz döngü."""
    last_warn_time = 0
    warn_cooldown = 300 # 5 dakika (Aynı uyarının sürekli tekrarlanmaması için)

    print(">>> [SİSTEM] Termal Gözcü donanım limitlerini izlemeye başladı. <<<")
    
    while True:
        try:
            cpu = get_cpu_temp()
            gpu = get_gpu_temp()
            current_time = time.time()

            # Uyarı mekanizması (Sadece cooldown süresi geçtiyse tetiklenir)
            if current_time - last_warn_time > warn_cooldown:
                
                # Senaryo 1: İşlemci 95 dereceyi aşarsa
                if cpu and cpu > 95:
                    sesli_uyari("Efendim, işlemci sıcaklığı kritik eşiği aştı. Şu an doksan beş derecenin üzerinde. Termal yönetimi kontrol etmenizi öneririm.")
                    last_warn_time = current_time
                
                # Senaryo 2: Ekran kartı 75 - 85 derece arasında olursa
                elif gpu and (75 <= gpu <= 85):
                    sesli_uyari(f"Efendim, ekran kartı sıcaklığı {gpu} dereceye ulaştı. Üst limit sınırlarında geziniyorsunuz.")
                    last_warn_time = current_time

        except Exception:
            pass
        
        time.sleep(10) # Sistemi yormamak için 10 saniyede bir kontrol eder

def gozculugu_baslat():
    """Bu fonksiyon çağrıldığında izleme arka planda bir hayalet gibi başlar."""
    t = threading.Thread(target=termal_takip_dongusu, daemon=True)
    t.start()
def anlik_sicaklik_raporu():
    print(">>> [SİSTEM] Termal okuma fonksiyonu TETİKLENDİ! Sensörlere giriliyor...")
    
    # 1. Ekran Kartını Kontrol Et
    try:
        print(">>> [SİSTEM] NVIDIA Ekran kartı sensörü aranıyor...")
        gpu = get_gpu_temp()
        print(f">>> [SİSTEM] GPU Sonuç: {gpu} derece")
    except Exception as e:
        gpu = None
        print(f">>> [SİSTEM] GPU Hata: {e}")

    # 2. İşlemciyi Kontrol Et
    try:
        print(">>> [SİSTEM] İşlemci (WMI) sensörü aranıyor... (Kilitlenme ihtimaline karşı izleniyor)")
        cpu = get_cpu_temp()
        print(f">>> [SİSTEM] CPU Sonuç: {cpu} derece")
    except Exception as e:
        cpu = None
        print(f">>> [SİSTEM] CPU Hata: {e}")

    rapor = ""
    if cpu: rapor += f"İşlemci: {cpu} derece. "
    if gpu: rapor += f"Ekran Kartı: {gpu} derece. "
        
    if not rapor:
        print(">>> [SİSTEM] DİKKAT: Hiçbir sensörden veri alınamadı!")
        return "SİSTEM BİLGİSİ: Anakart sensör okumayı reddetti. Kullanıcıya 'Efendim, anakart güvenlik duvarı sensör verilerini gizliyor' şeklinde havalı bir cevap ver."
        
    print(f">>> [SİSTEM] Jarvis'in beynine giden ham veri: {rapor}")
    
    return (f"SİSTEM BİLGİSİ: Kullanıcı anlık sıcaklığı sordu. Donanım verileri şu şekilde: {rapor}. "
            f"Lütfen efendinize bu verileri kullanarak kısa ve havalı bir durum raporu geç.")