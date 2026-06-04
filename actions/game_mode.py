import os
import time

def activate_game_mode(game_name="ets2"):
    
    # 1. Dosya Gezgini pencerelerini GÜVENLİCE kapatır (Masaüstünü çökertmez)
    os.system('powershell -command "(New-Object -comObject Shell.Application).Windows() | foreach-object {$_.quit()}"')
    
    # 2. Tarayıcıları tüm alt sekmeleriyle (YouTube vs.) birlikte KÖKÜNDEN yok eder
    # (/F: Zorla kapat, /T: Bağlı tüm alt işlemleri kapat)
    os.system("taskkill /F /IM chrome.exe /T >nul 2>&1")
    os.system("taskkill /F /IM msedge.exe /T >nul 2>&1")
    
    time.sleep(1)

    # Eğer sadece temizlik istediyse oyunu açmadan dur
    if game_name.lower() in ["yok", "temizlik", "sadece temizlik", "none", "hiçbiri"]:
        return "Sistem temizlendi efendim. Klasörler ve tarayıcılar tamamen sonlandırıldı."

    # 3. Oyun başlatma kısmı
    try:
        if "civ" in game_name.lower() or "civilization" in game_name.lower():
            os.startfile("steam://rungameid/289070")
            launched_game = "Civilization VI"
        elif "truck" in game_name.lower() or "ets" in game_name.lower():
            os.startfile("steam://rungameid/227300")
            launched_game = "Euro Truck Simulator 2"
        else:
            os.startfile("steam://rungameid/227300")
            launched_game = "Euro Truck Simulator 2"
    except Exception as e:
        return f"Sistem temizlendi ancak oyun açılırken bir hata oluştu efendim: {str(e)}"
    
    return f"Temizlik tamamlandı. {launched_game} başlatılıyor."