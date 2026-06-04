import speech_recognition as sr
import subprocess
import time
import os
import sys

# Klasör yolunu otomatik ayarla (Nerede olursa olsun çalışır)
JARVIS_PATH = os.path.dirname(os.path.abspath(__file__))

# API KEY (Buraya anahtarını yazabilirsin veya boş bırakıp main.py içinden okutabilirsin)
os.environ["GEMINI_API_KEY"] = ""

r = sr.Recognizer()

# Dinleme hassasiyeti
r.non_speaking_duration = 0.3 
r.pause_threshold = 0.4
r.energy_threshold = 400

print(">>> [SİSTEM] Mikrofon kalibre ediliyor, lutfen 1 saniye sessiz kalin... <<<")

with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source, duration=1)
    print(">>> Kesintisiz Gizli Casus Devrede. Seslenmeniz yeterli. <<<")
    
    while True:
        try:
            # Dinleme
            audio = r.listen(source, timeout=5, phrase_time_limit=4)
            text = r.recognize_google(audio, language="tr-TR").lower()
            print(f"Duyulan ses: {text}")
            
            text_temiz = text.strip()
            
            # Tetikleyiciler
            tetikleyiciler = ["jarvis", "servis", "jervis", "carvis", "şarvis", "ceviz", "charles", "wake up", "veyk ap", "uyan"]
            
            if any(kelime in text_temiz for kelime in tetikleyiciler):
                print(">>> Sifre onaylandi! Jarvis baslatiliyor... <<<")
                
                # GÜNCEL VE ÇALIŞAN KOMUT:
                # 'cwd=JARVIS_PATH' sayesinde kod artık her zaman kendi klasörünü bulur.
                subprocess.Popen('start cmd /k "python main.py"', shell=True, cwd=JARVIS_PATH)
                
                # Nöbetçiyi uyut
                time.sleep(8)
                print(">>> Casus tekrar dinlemede... <<<")
                
        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            pass
        except Exception as e:
            print(f"Bir hata oluştu: {e}")
            time.sleep(2)