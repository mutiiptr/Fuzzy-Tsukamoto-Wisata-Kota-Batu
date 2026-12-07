# 🏔️ Batu Smart Tourism — SPK Rekomendasi Wisata Kota Batu (Metode Fuzzy Tsukamoto)

**Project Pengganti UAS — Mata Kuliah Artificial Intelligence (Kelas A)**  
**Dosen Pengampu:** Hani Nurhayati, M.T.  
**Program Studi:** Teknik Informatika, UIN Maulana Malik Ibrahim Malang  

### 👥 Anggota Kelompok 8
1. **Mutiara Putri Faradilla** (NIM: 240605110113)  
2. **Vanya Nyssa Maulida** (NIM: 240605110104)  

- **Kelas:** Artificial Intelligence (A)  
- **Dosen Pengampu:** Hani Nurhayati, M.T.  
- **Program Studi:** Teknik Informatika, UIN Maulana Malik Ibrahim Malang  

---

## 📂 Daftar Berkas Proyek
| Berkas | Fungsi Utama |
|---|---|
| `fuzzy_wisata_gui.html` | **Aplikasi Web Utama (Standalone GUI)** — Peta Leaflet Kota Batu, ranking 12 destinasi real-time, grafik fungsi keanggotaan `Chart.js`, dan kalkulator uji manual. Bisa langsung dibuka klik 2x di browser! |
| `flyer_uas_kelompok8.html` | **Flyer 1 Halaman A4** — Berisi Judul, Masalah, Tujuan, Desain, Hasil & Analisa, serta Kesimpulan sesuai instruksi UAS (`Ctrl + P` untuk simpan ke PDF). |
| `fuzzy_tsukamoto.py` | **Core AI Engine Python** — Implementasi murni Fuzzifikasi, Inferensi 27 Rule `IF-THEN`, Dijkstra jarak terpendek, dan Defuzzifikasi Rata-Rata Terbobot Tsukamoto. |
| `app.py` | **Backend REST API & Web Server** (`http.server` bawaan Python, port `8080`, tanpa instalasi library eksternal). |
| `test_fuzzy.py` | **Automated Unit Testing (`unittest`)** — 7 pengujian formal memvalidasi kelengkapan 27 rule, monotonisitas Tsukamoto, dan kecocokan 100% dengan hitungan manual. |
| `dataset_wisata_batu.csv` | Dataset empiris 14 lokasi (12 destinasi wisata + 2 hub transportasi/akomodasi) di Kota Batu. |
| `matriks_jarak_batu.csv` | Matriks konektivitas jarak (km) dan waktu tempuh (menit) antarlokasi di Kota Batu. |
| `ARTIKEL_DAN_SUMBER_DATA.md` | Dokumentasi rujukan artikel jurnal ilmiah dan sumber web publik data sekunder resmi (BMKG, JTP Group, Google Maps). |

---

## 📖 Landasan Teori & Rujukan Artikel Jurnal Ilmiah
Sesuai instruksi UAS (*"Jika pembuatan aplikasi menggunakan artikel, maka sertakan pula artikel nya"*), proyek ini merujuk pada publikasi ilmiah:
1. **Artikel Utama (SPK Wisata Fuzzy Tsukamoto):**
   - Putri, O. R., Hamzah, A., & Fatkhiyah, E. (2023). *Sistem Pendukung Keputusan Pemilihan Objek Wisata Alam Di Daerah Istimewa Yogyakarta Dengan Metode Fuzzy Tsukamoto*. **Jurnal SCRIPT**, 11(1). DOI: [10.34151/script.v11i1.4765](https://doi.org/10.34151/script.v11i1.4765).
2. **Artikel Prediksi Cuaca Kota Batu:**
   - Wahyuni, I., & Ahda, F. (2018). *Pemodelan Fuzzy Inference System Tsukamoto Untuk Prediksi Curah Hujan Studi Kasus Kota Batu*. Jurnal Ilmiah Teknologi Informasi Asia (JITIKA).

### 🌐 Sumber Data Sekunder Terverifikasi:
- **Parameter Curah Hujan (0–20 mm/jam):** Standar Klasifikasi Intensitas Hujan per Jam Badan Meteorologi, Klimatologi, dan Geofisika (**BMKG**).
- **Tarif Tiket & Parkir Wisata:** Situs resmi pengelola Jawa Timur Park Group ([jtp.id](https://jtp.id)), Taman Rekreasi Selecta ([selectabatu.com](https://selectabatu.com)), serta retribusi resmi wisata alam Kota Batu.
- **Jarak & Koordinat Lintang-Bujur:** Rute fisik Google Maps & OpenStreetMap Kota Batu.

---

## ⚡ Cara Menjalankan Aplikasi

### Cara 1: Paling Praktis (Tanpa Terminal)
1. Klik 2x berkas **`fuzzy_wisata_gui.html`** untuk membuka aplikasi utama di Chrome / Edge.
2. Klik 2x berkas **`flyer_uas_kelompok8.html`**, lalu tekan `Ctrl + P` (pilih *Save as PDF*, *Paper size: A4*, centang *Background graphics*) untuk mendapatkan file **`Flyer_UAS_AI_Kelompok8.pdf`** tepat **1 halaman**.

### Cara 2: Menjalankan via Server Python & Unit Test
```powershell
python test_fuzzy.py
python fuzzy_tsukamoto.py
python app.py
```
Lalu buka:
- Aplikasi Web: `http://localhost:8080/gui`
- Flyer 1 Halaman: `http://localhost:8080/flyer`

---

## 📦 Checklist Pengumpulan ke Google Drive Dosen (Maks. 14 Desember 2026)
Buat satu folder bernama misal **`Kelompok 8_Mutiara Putri_Vanya Nyssa_Fuzzy Tsukamoto`** di link Drive pengumpulan, berisi:
1. **Flyer 1 Halaman (`.pdf`)** — hasil simpan PDF dari `flyer_uas_kelompok8.html`.
2. **Video Program Aplikasi & Penjelasan (`.mp4`, maks. 3 menit)**.
3. **Artikel Jurnal Acuan (`.pdf`)** — jurnal *SCRIPT* (DOI: `10.34151/script.v11i1.4765`).
