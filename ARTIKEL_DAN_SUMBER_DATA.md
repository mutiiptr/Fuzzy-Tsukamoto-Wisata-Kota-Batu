# 📚 ARTIKEL & REFERENSI ILMIAH ACUAN SISTEM
**Project Pengganti UAS Artificial Intelligence (Kelas A)**  
**Topik:** Sistem Pendukung Keputusan Rekomendasi Kelayakan Wisata Kota Batu Berdasarkan Kondisi Cuaca, Anggaran, dan Jarak Menggunakan Logika Fuzzy Tsukamoto  
**Kelompok 8:**  
1. **Mutiara Putri Faradilla** (NIM: 240605110113)  
2. **Vanya Nyssa Maulida** (NIM: 240605110104)  
**Dosen Pengampu:** Hani Nurhayati, M.T. (UIN Maulana Malik Ibrahim Malang)

---

## 📌 I. Artikel Jurnal Ilmiah Acuan (Sesuai Syarat UAS)
Sesuai instruksi dosen: *"Jika pembuatan aplikasi menggunakan artikel, maka sertakan pula artikel nya"*, berikut adalah artikel jurnal ilmiah yang menjadi landasan teori dan pemodelan sistem ini:

1. **Artikel Acuan Utama (Fuzzy Tsukamoto untuk Rekomendasi Wisata):**
   - **Judul:** *Sistem Pendukung Keputusan Pemilihan Objek Wisata Alam Di Daerah Istimewa Yogyakarta Dengan Metode Fuzzy Tsukamoto*
   - **Penulis:** Oktaviani Rahmita Putri, Amir Hamzah, Erfanti Fatkhiyah
   - **Publikasi:** *Jurnal SCRIPT*, Vol. 11, No. 1, Universitas AKPRIND Indonesia.
   - **DOI / Link:** [https://doi.org/10.34151/script.v11i1.4765](https://doi.org/10.34151/script.v11i1.4765)
   - **Relevansi Acuan:** Menjadi acuan pemodelan Sistem Pendukung Keputusan (SPK) multi-kriteria berbasis Fuzzy Tsukamoto, perancangan fungsi keanggotaan linier bahu/segitiga, inferensi operator MIN, dan defuzzifikasi rata-rata terbobot (*weighted average*).

2. **Artikel Acuan Wilayah & Prediksi Cuaca Kota Batu:**
   - **Judul:** *Pemodelan Fuzzy Inference System Tsukamoto Untuk Prediksi Curah Hujan Studi Kasus Kota Batu*
   - **Penulis:** I. Wahyuni & F. Ahda (2018)
   - **Publikasi:** *Jurnal Ilmiah Teknologi Informasi Asia (JITIKA)*, Institut Teknologi dan Bisnis Asia Malang.
   - **Relevansi Acuan:** Memvalidasi karakteristik fluktuasi curah hujan dan mikroklimat pegunungan Kota Batu serta penerapan model inferensi Tsukamoto dalam domain meteorologi lokal.

---

## 📊 II. Sumber Data Sekunder Terverifikasi (Web Publik Resmi)
Dataset yang digunakan dalam berkas `dataset_wisata_batu.csv` dan `matriks_jarak_batu.csv` bersumber dari portal web publik dan data instansi resmi:

| Parameter Data | Nilai / Satuan | Sumber Web Publik Resmi |
|---|---|---|
| **Intensitas Curah Hujan ($X_1$)** | 0 – 20 mm/jam (Cerah, Gerimis, Lebat) | **Badan Meteorologi, Klimatologi, dan Geofisika (BMKG)**: Standar Klasifikasi Intensitas Curah Hujan per Jam (Peraturan BMKG No. 9 Tahun 2014). |
| **Tarif Tiket Masuk & Wahana** | Rp 0 – Rp 140.000 / orang | **Portal Resmi Pengelola Wisata Kota Batu:**<br>&bull; Jawa Timur Park Group ([https://jtp.id](https://jtp.id)): Jatim Park 2, Museum Angkut, Jatim Park 3, BNS.<br>&bull; Situs Resmi Taman Rekreasi Selecta ([https://selectabatu.com](https://selectabatu.com)).<br>&bull; Ekowisata Perhutani & Desa Wisata Kota Batu (Paralayang, Coban Rondo, Coban Rais, San Terra). |
| **Tarif Parkir Riil** | Motor (Rp 3rb–5rb), Mobil (Rp 5rb–10rb) | Perda Retribusi Parkir Tempat Rekreasi Kota Batu & Ketentuan Resmi Pengelola Wahana. |
| **Koordinat Lintang-Bujur & Rute** | Latitude, Longitude, Jarak (km), Waktu (menit) | **OpenStreetMap API & Google Maps Routing Kota Batu** (mengukur jarak rute fisik dari *Pusat Penginapan Kota Batu / Stasiun Malang* ke masing-masing destinasi). |

---

## 🎯 III. Integrasi dalam Aplikasi & Flyer
Kedua sumber rujukan di atas telah diintegrasikan langsung ke dalam:
1. **Flyer 1 Halaman A4 (`flyer_uas_kelompok8.html`):** Ditambahkan *footnote* rujukan jurnal dan sumber data resmi.
2. **Aplikasi Web (`fuzzy_wisata_gui.html`):** Ditambahkan panel *Sumber Data & Rujukan Jurnal* pada tab penjelasan.
3. **Dokumentasi Utama (`README.md`):** Ditambahkan bab *Landasan Teori & Referensi Jurnal*.
