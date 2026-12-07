# 🎬 Script Presentasi Video Demo UAS AI (Duo: Mutiara & Vanya)
**Gaya Bahasa:** Santai, mengalir, tetap jelas secara teknis  
**Target Durasi:** ± **2 menit 40 detik** *(Aman di bawah batas maksimal 3 menit)*

---

## 💡 Persiapan Sebelum Rekam Layar
1. Buka [fuzzy_wisata_gui.html](file:///C:/Users/Mutiara%20Putri/OneDrive/KULIAH/SEM%205/ARTIFICIAL%20INTELLIGENCE/Projek-UAS-Fuzzy-Wisata-Batu/fuzzy_wisata_gui.html) di Chrome/Edge (dalam kondisi awal kosong/fresh).
2. Buka [flyer_uas_kelompok8.html](file:///C:/Users/Mutiara%20Putri/OneDrive/KULIAH/SEM%205/ARTIFICIAL%20INTELLIGENCE/Projek-UAS-Fuzzy-Wisata-Batu/flyer_uas_kelompok8.html) di tab sebelah (untuk pembukaan/penutup sekilas).

---

## 🎙️ Pembagian Dialog & Aksi Layar

### 1. Pembukaan & Masalah (00:00 – 00:35 | 35 detik)
* **Layar:** Tampilkan **Flyer 1 Halaman** sekilas, lalu pindah ke **Tab 1: Rekomendasi & Peta**.
* **Mutiara:**
  > "Halo semuanya, assalamu'alaikum! Saya Mutiara Putri Faradilla..."
* **Vanya:**
  > "...dan saya Vanya Nyssa Maulida. Di Project Pengganti UAS AI ini, kami bikin aplikasi **Rekomendasi Wisata Kota Batu** pakai metode **Fuzzy Tsukamoto**."
* **Mutiara:**
  > "Kenapa topik ini? Karena kalau main ke Batu, cuacanya kan gampang banget berubah—pagi cerah, siangnya tiba-tiba hujan deras. Belum lagi kita harus mikirin budget dan jaraknya. Kalau pakai logika biasa yang kaku, sistem cuma bisa bilang *ya* atau *nggak*. Nah, dengan Fuzzy Tsukamoto, sistem bisa ngasih skor kelayakan dari **0 sampai 100** yang lebih masuk akal sesuai kondisi di lapangan."

---

### 2. Cara Kerja & Konsep Fuzzy Tsukamoto (00:35 – 01:10 | 35 detik)
* **Layar:** Klik tab **Grafik Fungsi Keanggotaan**, scroll pelan menunjukkan 4 grafiknya.
* **Vanya:**
  > "Singkatnya, di balik layar aplikasi ini ada **3 input utama** yang dihitung:
  > pertama **Cuaca** (Cerah, Gerimis, Lebat), kedua **Rasio Biaya** tiket plus parkir terhadap budget kita (Hemat, Sedang, Mahal), dan ketiga **Jarak Tempuh** (Dekat, Sedang, Jauh).
  > Khusus tempat wisata **Indoor**, gangguan hujannya otomatis kita kurangi 75% karena kan ada atapnya, jadi tetap aman dikunjungi."
* **Mutiara:**
  > "Ketiga input itu diproses pakai **27 aturan IF-THEN** ($3 \times 3 \times 3$), dicari nilai minimalnya ($\alpha$-predikat), terus dihitung nilai akhirnya pakai rata-rata terbobot Tsukamoto."

---

### 3. Demo Aplikasi: Cerah vs Hujan Deras (01:10 – 02:00 | 50 detik)
* **Layar:** Balik ke tab **Rekomendasi & Peta**.
  1. Klik kartu cuaca **Cerah**, ketik/klik budget **Rp300rb**, lalu klik **"Tampilkan Rekomendasi"**.
  2. Tunjukkan hasil #1 dan titik hijau di peta.
  3. Setelah itu klik kartu **Hujan Deras** $\rightarrow$ klik lagi **"Tampilkan Rekomendasi"**.
* **Vanya:**
  > "Oke, langsung kita coba aplikasinya. Misal kita lagi di Hotel Batu, naik mobil, punya budget **300 ribu**, dan cuacanya lagi **Cerah**. Kita klik *Tampilkan Rekomendasi*... nah, langsung muncul 12 destinasi lengkap sama peta sebarannya. Peringkat satunya **Alun-Alun Batu** dengan skor **100**, disusul **Istana Brawijaya** dan **Paralayang**."
* **Mutiara:**
  > "Sekarang coba bayangin tiba-tiba turun **Hujan Deras**. Kita ganti cuacanya ke *Hujan Deras*, terus klik tampilkan lagi. Kelihatan kan bedanya? Tempat outdoor kayak Paralayang sama Alun-Alun langsung turun jadi merah di bawah 50, sedangkan tempat **Indoor** kayak **Istana Brawijaya**, **Museum Angkut**, dan **Jatim Park 3** otomatis naik ke posisi 1, 2, dan 3!"

---

### 4. Bedah Hitungan & Uji 27 Aturan (02:00 – 02:25 | 25 detik)
* **Layar:** Klik **"Bedah Hitungan Fuzzy"** di kartu Museum Angkut (tunjukkan tabel aturan aktif & rumus $\Sigma(\alpha_i \cdot z_i) / \Sigma\alpha_i$), lalu buka sekilas tab **Uji 27 Aturan**.
* **Vanya:**
  > "Kalau mau ngecek perhitungannya, tinggal klik **Bedah Hitungan Fuzzy**. Di sini kelihatan lengkap mulai dari nilai keanggotaan, aturan mana aja yang aktif, sampai rumus akhir defuzzifikasinya. Terus di tab **Uji 27 Aturan** ini, kita bisa lihat daftar lengkap semua 27 aturan IF-THEN yang jadi otak sistemnya, sekaligus nyoba masukin angka bebas buat ngecek kecocokan rumus program sama hitungan manual—dan hasilnya udah cocok 100%."

---

### 5. Penutup (02:25 – 02:40 | 15 detik)
* **Layar:** Kembali ke tampilan penuh aplikasi atau **Flyer 1 Halaman**.
* **Mutiara:**
  > "Jadi kesimpulannya, aplikasi ini bisa bantu wisatawan milih destinasi di Kota Batu secara real-time sesuai cuaca, budget, dan jarak."
* **Vanya:**
  > "Sekian demo singkat dari kami berdua. Terima kasih banyak, wassalamu'alaikum warahmatullahi wabarakatuh!"
