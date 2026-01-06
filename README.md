# 📞 Simulasi Antrean Call Center Asuransi Y  
**Tugas Akhir Praktikum Modul 14**  
Universitas Bale Bandung  

**Nama** : Ardi Kamal Karima  
**NIM**  : 301230023  
**Kelas**: 5C  

---

## 🌐 Gambaran Umum
Aplikasi ini merupakan simulasi sistem antrean pada call center Asuransi Y yang dibangun menggunakan pendekatan **Discrete Event Simulation (DES)** dengan bantuan library **SimPy** dan ditampilkan dalam bentuk dashboard web interaktif menggunakan **Streamlit**.

Simulasi ini bertujuan untuk membandingkan performa sistem layanan pelanggan berdasarkan dua skenario jumlah agen berbeda, yaitu **10 agen** dan **15 agen**, guna mengetahui pengaruh jumlah agen terhadap waktu tunggu dan kualitas pelayanan.

---

## ⚙️ Teknologi yang Digunakan
| Komponen | Keterangan |
|--------|------------|
| Python 3 | Bahasa pemrograman utama |
| Streamlit | Framework web dashboard |
| SimPy | Library simulasi kejadian diskrit |
| Pandas | Pengolah data |
| Matplotlib | Visualisasi grafik |

---

## 📁 Struktur File
📦 callcenter_simulation
┣ 📄 app.py
┣ 📄 simulated_call_centre.csv
┗ 📄 README.md

---

## 📊 Parameter Simulasi
| Parameter | Nilai |
|---------|------|
| Durasi simulasi | 480 menit (8 jam) |
| Pola kedatangan | Distribusi Poisson |
| Rata-rata kedatangan | 1 panggilan / menit |
| Distribusi layanan | Eksponensial |
| Rata-rata layanan | 6 menit / panggilan |
| Skenario A | 10 Agen |
| Skenario B | 15 Agen |

---

## 🚀 Cara Instalasi
1. **Pastikan Python sudah terpasang**
   ```bash
   python --version
2. **Install library yang dibutuhkan**
   ```bash
   pip install streamlit simpy pandas matplotlib
3. **Jalankan Aplikasi**
   ```bash
   streamlit run app.py

## 🖥️ Fitur Aplikasi
Simulasi antrean berbasis kejadian diskrit
Dashboard interaktif responsif (HP & Laptop)
Grafik histogram waktu tunggu & waktu sistem
Grafik urutan pelanggan vs waktu tunggu
Statistik real-time
Analisis naratif otomatis

## 🧾 Output yang Dihasilkan
| Output                 | Keterangan              |
| ---------------------- | ----------------------- |
| Rata-rata waktu tunggu | Efisiensi layanan       |
| Waktu tunggu maksimum  | Identifikasi bottleneck |
| Total waktu di sistem  | Beban layanan           |
| Grafik distribusi      | Pola antrean            |

## 📌 Interpretasi
Hasil simulasi menunjukkan bahwa penambahan jumlah agen secara signifikan menurunkan waktu tunggu nasabah dan meningkatkan kualitas pelayanan.
Skenario 15 agen menghasilkan sistem yang lebih stabil, cepat, dan minim antrean dibanding skenario 10 agen.

## 🏁 Penutup
Aplikasi ini dapat digunakan sebagai alat bantu pengambilan keputusan dalam menentukan jumlah agen optimal pada sistem call center berdasarkan data simulasi.
“Antrean adalah bahasa sabar, dan simulasi adalah caranya kita menerjemahkan sabar menjadi angka.”
© 2026 — Ardi Kamal Karima | Universitas Bale Bandung
