# Laporan Riset & Dokumentasi Teknis: IHSG Algorithmic Trading Bot

---

## Ringkasan Eksekutif
Laporan ini merangkum hasil riset mengenai arsitektur, teknologi, dan alur kerja pembuatan bot trading otomatis menggunakan bahasa pemrograman Python, khususnya untuk pasar saham Indonesia (IHSG). Berbeda dengan sistem eksekusi otomatis penuh, bot ini dirancang sebagai sistem otomasi yang mengambil data pasar melalui API, memproses logika indikator teknikal secara real-time, dan memberikan sinyal notifikasi beli/jual untuk mendukung pengambilan keputusan investasi yang terukur dan objektif.

---

## 1. Arsitektur Sistem Bot Trading
Sistem bot trading ini terdiri dari tiga lapisan (*layer*) utama yang saling berinteraksi:

- **Data Ingestion Layer**: Bertugas mengambil data historis (OHLCV) dan data real-time dari Bursa Efek Indonesia (BEI) melalui API Yahoo Finance (`yfinance`). Sistem melakukan penarikan data secara berkala sesuai dengan interval yang ditentukan (15 menit) untuk mendeteksi pergerakan harga terkini.
- **Strategy & Logic Engine**: "Otak" dari bot. Menerima data mentah, memformatnya ke dalam bentuk Pandas DataFrame, dan menghitung indikator teknikal seperti RSI (*Relative Strength Index*) dan SMA (*Simple Moving Average*). Jika kondisi algoritma terpenuhi (misalnya kondisi Golden Cross atau RSI Oversold), engine akan memicu sinyal.
- **Alert Layer (Notification)**: Mengingat keterbatasan akses API eksekusi ritel di bursa lokal, lapisan ini difungsikan sebagai sistem notifikasi. Sinyal yang dihasilkan dikirim ke terminal dan dicatat dalam berkas log (`signals.txt`) agar pengguna dapat melakukan eksekusi manual secara cepat dan tepat.

---

## 2. Pustaka (Library) Python Utama
Pengembangan bot ini memanfaatkan ekosistem library Python yang kuat untuk pengolahan data finansial:

- **yfinance**: Library utama untuk penarikan data harga saham global dan lokal (IHSG). Menyediakan akses data historis dengan latensi yang rendah dan format yang mudah diolah.
- **Pandas & NumPy**: Digunakan untuk manipulasi data time-series dan kalkulasi matematika berkecepatan tinggi. Data dari API yang berformat JSON/DataFrame diolah untuk menghasilkan nilai indikator teknikal.
- **Python-dotenv**: Digunakan untuk manajemen konfigurasi dan kredensial melalui file `.env`, memastikan parameter seperti simbol saham (`TICKERS`) aman dan mudah diubah.
- **APScheduler**: Framework penjadwalan yang memungkinkan bot berjalan secara presisi mengikuti jam buka dan tutup pasar bursa tanpa intervensi manual setiap harinya.

---

## 3. Alur Pengembangan (Development Workflow)
Untuk memastikan stabilitas, pengembangan bot ini mengikuti siklus berikut:

1.  **Pengumpulan Data Historis**: Mengunduh data harga masa lalu melalui API untuk memastikan indikator teknikal memiliki basis data yang cukup (misal: mengambil data 6 bulan untuk menghitung SMA 50).
2.  **Perancangan Logika (Rule-Based Strategy)**:
    *   **Entry Rule**: Beli ketika terjadi Golden Cross (SMA 20 memotong SMA 50 dari bawah) atau RSI berada di bawah level 30 (Oversold).
    *   **Exit Rule**: Jual ketika terjadi Death Cross atau RSI berada di atas level 70 (Overbought).
3.  **Implementasi & Pengujian**: Menulis kode modular dan melakukan uji coba langsung (*dry run*) menggunakan mode `--now` untuk memvalidasi bahwa perhitungan indikator sesuai dengan data pasar real-time.

---

## 4. Keamanan & Infrastruktur (Deployment)
Tahap ini krusial untuk memastikan bot beroperasi secara konsisten dan aman:

### A. Keamanan Kredensial
Menggunakan *Environment Variables* melalui file `.env` agar parameter sensitif tidak tertulis langsung di dalam kode program (*not hardcoded*).

### B. Penanganan Kesalahan (Error Handling)
Menerapkan mekanisme *Exception Handling* (Try-Except) pada setiap pemanggilan API untuk menangani gangguan jaringan atau jika server penyedia data sedang mengalami pemeliharaan (*maintenance*).

### C. Lingkungan Produksi
- **Logging & Monitoring**: Menerapkan modul logging untuk mencatat setiap aktivitas (aktivitas fetch, sinyal yang muncul, dan error) ke dalam file `bot.log` untuk keperluan audit di masa mendatang.
- **Market Hours Logic**: Mengimplementasikan logika pemantauan jam bursa agar bot hanya aktif saat pasar dibuka, sehingga menghemat sumber daya server.

---

## Kesimpulan
Membuat bot trading bukan hanya tentang menemukan rumus indikator yang tepat, melainkan tentang membangun sistem perangkat lunak yang tangguh dan disiplin. Dengan memanfaatkan Python, sistem otomasi ini dapat memberikan keunggulan kompetitif bagi investor dalam memantau pasar saham secara objektif. Langkah selanjutnya yang direkomendasikan adalah melakukan deployment pada VPS agar bot dapat memantau bursa saham Indonesia secara nonstop sepanjang hari kerja.

---
*Disclaimer: Investasi saham memiliki risiko finansial. Gunakan bot ini dengan bijak.*
