import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import ctypes
import time
import os
import urllib.request

# Ambil ukuran resolusi layar monitor utama
sistemWindows = ctypes.windll.user32
lebarLayar = sistemWindows.GetSystemMetrics(0)
tinggiLayar = sistemWindows.GetSystemMetrics(1)

# Kode perintah perangkat keras mouse pada Windows
GERAK_MOUSE = 0x0001
TEKAN_KIRI = 0x0002
LEPAS_KIRI = 0x0004
KOORDINAT_ABSOLUT = 0x8000

def gerakkanKursor(x, y):
    posisiAbsolutX = int(x * 65535 / lebarLayar)
    posisiAbsolutY = int(y * 65535 / tinggiLayar)
    sistemWindows.mouse_event(GERAK_MOUSE | KOORDINAT_ABSOLUT, posisiAbsolutX, posisiAbsolutY, 0, 0)

def tekanKlikKiri():
    sistemWindows.mouse_event(TEKAN_KIRI, 0, 0, 0, 0)

def lepasKlikKiri():
    sistemWindows.mouse_event(LEPAS_KIRI, 0, 0, 0, 0)

folderSkrip = os.path.dirname(os.path.abspath(__file__))
lokasiModel = os.path.join(folderSkrip, 'hand_landmarker.task')

# Jika file model belum ada, unduh otomatis
if not os.path.exists(lokasiModel):
    urlModel = 'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task'
    urllib.request.urlretrieve(urlModel, lokasiModel)

# Pengaturan model deteksi tangan MediaPipe
opsiDasar = python.BaseOptions(model_asset_path=lokasiModel)
opsiDetektor = vision.HandLandmarkerOptions(
    base_options=opsiDasar,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
deteksiTangan = vision.HandLandmarker.create_from_options(opsiDetektor)

# Menyalakan kamera webcam (0 = kamera bawaan)
kamera = cv2.VideoCapture(0)
lebarKamera, tinggiKamera = 640, 480
kamera.set(3, lebarKamera)
kamera.set(4, tinggiKamera)

# Pengaturan sensitivitas gerakan kursor dan batas area 
tingkatKehalusan = 2       
batasTepiKamera = 140   

posisiAwalX, posisiAwalY = 0, 0
posisiSekarangX, posisiSekarangY = 0, 0
sedangMenggambar = False
waktuMulaiKepal = 0

while True:
    berhasil, gambar = kamera.read()
    if not berhasil:
        break

    # Membalik gambar agar gerakan tangan sesuai arah kursor, dan mengubah format warna untuk MediaPipe
    gambar = cv2.flip(gambar, 1)
    gambarRgb = cv2.cvtColor(gambar, cv2.COLOR_BGR2RGB)
    
    gambarMediapipe = mp.Image(image_format=mp.ImageFormat.SRGB, data=gambarRgb)
    waktuSekarangMs = int(time.time() * 1000)
    hasilDeteksi = deteksiTangan.detect_for_video(gambarMediapipe, waktuSekarangMs)

    # Menggambar kotak batas area aktif cursor di kamera
    cv2.rectangle(gambar, (batasTepiKamera, batasTepiKamera), 
                  (lebarKamera - batasTepiKamera, tinggiKamera - batasTepiKamera), (255, 255, 255), 1)

    if hasilDeteksi.hand_landmarks:
        for titikTangan in hasilDeteksi.hand_landmarks:
            # Mengambil titik pergelangan tangan (0) dan pangkal jari tengah (9) untuk mencari pusat telapak
            pergelangan = titikTangan[0]
            pangkalJariTengah = titikTangan[9]
            
            pusatTelapakX = int(((pergelangan.x + pangkalJariTengah.x) / 2) * lebarKamera)
            pusatTelapakY = int(((pergelangan.y + pangkalJariTengah.y) / 2) * tinggiKamera)

            # Daftar nomor titik ujung jari (8, 12, 16, 20) dan sendi tengah jari (6, 10, 14, 18)
            daftarUjungJari = [8, 12, 16, 20]
            daftarSendiTengah = [6, 10, 14, 18]
            
            jumlahJariTerlipat = 0
            for ujung, sendi in zip(daftarUjungJari, daftarSendiTengah):
                if titikTangan[ujung].y > titikTangan[sendi].y:
                    jumlahJariTerlipat += 1

            # --- KONDISI 1: TANGAN MENGEPAL ---
            if jumlahJariTerlipat > 2:
                if not sedangMenggambar:
                    tekanKlikKiri()
                    sedangMenggambar = True
                    waktuMulaiKepal = time.time()
                
                # Jeda 0.075 detik 
                if time.time() - waktuMulaiKepal > 0.075:
                    targetX = np.interp(pusatTelapakX, (batasTepiKamera, lebarKamera - batasTepiKamera), (0, lebarLayar))
                    targetY = np.interp(pusatTelapakY, (batasTepiKamera, tinggiKamera - batasTepiKamera), (0, tinggiLayar))

                    posisiSekarangX = posisiAwalX + (targetX - posisiAwalX) / tingkatKehalusan
                    posisiSekarangY = posisiAwalY + (targetY - posisiAwalY) / tingkatKehalusan

                    gerakkanKursor(posisiSekarangX, posisiSekarangY)
                    posisiAwalX, posisiAwalY = posisiSekarangX, posisiSekarangY

                cv2.circle(gambar, (pusatTelapakX, pusatTelapakY), 8, (0, 0, 255), cv2.FILLED)
                cv2.putText(gambar, "tekan", (50, 50), cv2.FONT_ITALIC, 1, (0, 0, 255), 2)

            # --- KONDISI 2: TANGAN TERBUKA ---
            else:
                if sedangMenggambar:
                    lepasKlikKiri()
                    sedangMenggambar = False

                targetX = np.interp(pusatTelapakX, (batasTepiKamera, lebarKamera - batasTepiKamera), (0, lebarLayar))
                targetY = np.interp(pusatTelapakY, (batasTepiKamera, tinggiKamera - batasTepiKamera), (0, tinggiLayar))

                posisiSekarangX = posisiAwalX + (targetX - posisiAwalX) / tingkatKehalusan
                posisiSekarangY = posisiAwalY + (targetY - posisiAwalY) / tingkatKehalusan

                gerakkanKursor(posisiSekarangX, posisiSekarangY)
                posisiAwalX, posisiAwalY = posisiSekarangX, posisiSekarangY

                cv2.circle(gambar, (pusatTelapakX, pusatTelapakY), 8, (0, 255, 0), cv2.FILLED)

    else:
        if sedangMenggambar:
            lepasKlikKiri()
            sedangMenggambar = False

    cv2.imshow("Tekan Q untuk Keluar", gambar)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Tutup program
if sedangMenggambar:
    lepasKlikKiri()

deteksiTangan.close()
kamera.release()
cv2.destroyAllWindows()