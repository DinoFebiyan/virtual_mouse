# Virtual Mouse — Kontrol Kursor & Menggambar Berbasis Gerakan Tangan
https://github.com/user-attachments/assets/ef32d3db-9ce3-4cbc-88a0-f062b28ce73e
**Virtual Mouse** adalah aplikasi *computer vision* berbasis Python dan MediaPipe yang memungkinkan pengguna menggerakkan kursor mouse serta menggambar di layar komputer tanpa menyentuh perangkat keras fisik. 

Proyek ini dirancang khusus sebagai **media terapi motorik halus dan ekspresi visual bagi anak-anak dengan spektrum autisme (ASD)**, menggunakan gestur tangan alami yang sederhana (tangan terbuka untuk mengarahkan mouse, tangan mengepal untuk menggambar).

---

## ✨ Fitur Utama

* **Kontrol Tanpa Sentuhan (Touchless):** Menggunakan webcam standar untuk melacak pergerakan telapak tangan secara *real-time*.
* **Pusat Telapak Tangan Stabil:** Titik kendali kursor dikunci di tengah telapak tangan, sehingga kursor tidak meleset atau bergeser saat tangan berubah posisi dari terbuka menjadi mengepal.
* **Indikator Visual:** 
  * 🟢 **Lingkaran Hijau:** Memindahkan posisi mouse.
  * 🔴 **Lingkaran Merah (`menekan`):** Mode menahan klik kiri (tangan mengepal).
* **Pengaman Otomatis:** Jika tangan keluar dari jangkauan kamera saat sedang menggambar, sistem otomatis melepas tombol klik agar kursor tidak tersangkut.

---

## 🚀 Cara Mengunduh(Tanpa Instal Python)

Bagi pendamping, guru, atau orang tua yang ingin langsung menjalankan aplikasi di **Windows 10 / 11** tanpa perlu melakukan pengaturan pemrograman:

1. 👉 ** [https://github.com/DinoFebiyan/virtual_mouse/releases/download/v1.0.0/virtual_mouse.zip](https://github.com/DinoFebiyan/virtual_mouse/releases/download/v1.0.0/virtual_mouse.zip) **
2. Ekstrak (*Extract All*) file `.zip` yang sudah diunduh ke dalam satu folder.
3. Buka folder hasil ekstrak tersebut, lalu klik dua kali file **`virtual_mouse.exe`**.
4. **Panduan Gestur:**
   * **Buka telapak tangan** di depan kamera (kotak batas putih) untuk menggerakkan kursor/kuas.
   * **Kepalkan tangan** untuk mulai menggambar (menahan klik kiri) dan gerakkan tangan.
   * **Buka kembali telapak tangan** untuk mengangkat.
   * Tekan tombol **`Q`** pada keyboard untuk menutup program.

*(Catatan: Pastikan file `virtual_mouse.exe` tetap berada satu folder dengan folder `_internal` agar aplikasi dapat berjalan normal).*
