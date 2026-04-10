# IHSG Algorithmic Trading Bot 📈

Bot trading otomatis berbasis Python yang dirancang untuk menganalisis saham di Bursa Efek Indonesia (IHSG) menggunakan strategi teknikal. Bot ini berfungsi sebagai sistem *screener* dan pemberi sinyal (*alert*) melalui terminal dan pencatatan berkas.

## 🚀 Fitur Utama
- **Data Real-time**: Mengintegrasikan data dari Yahoo Finance API.
- **Analisis Teknikal**: Menghitung RSI (Relative Strength Index) dan SMA (Simple Moving Average) Golden/Death Cross secara otomatis.
- **Smart Scheduler**: Berjalan otomatis mengikuti jam operasional Bursa Efek Indonesia (09:00 - 16:00 WIB).
- **Logging & History**: Mencatat setiap aktivitas dalam `bot.log` dan sinyal beli/jual dalam `signals.txt`.

## 🛠️ Instalasi

1. **Clone atau download** repositori ini ke komputer Anda.
2. **Install dependensi** yang diperlukan:
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Konfigurasi

Ubah file `.env` untuk menyesuaikan saham yang ingin dipantau dan parameter strategi:

```env
TICKERS=BBCA.JK,TLKM.JK,ASII.JK,BBRI.JK,BMRI.JK
RSI_PERIOD=14
SMA_SHORT=20
SMA_LONG=50
```

*Pastikan setiap kode saham diakhiri dengan `.JK` untuk pasar Indonesia.*

## 📈 Cara Penggunaan

Bot ini memiliki dua mode eksekusi:

### 1. Mode Cek Sekarang (Dry Run)
Gunakan mode ini untuk melihat sinyal dari seluruh saham yang dipantau saat ini juga.
```bash
python3 main.py --now
```

### 2. Mode Penjadwalan (Monitoring Kontinu)
Gunakan mode ini untuk membiarkan bot berjalan otomatis setiap 15 menit selama jam bursa aktif.
```bash
python3 main.py --schedule
```

## 📂 Struktur Proyek
- `main.py`: Titik masuk utama aplikasi.
- `config.py`: Pengaturan variabel lingkungan dan jam bursa.
- `src/data_ingestion.py`: Logika pengambilan data API.
- `src/logic_engine.py`: Perhitungan indikator dan logika strategi.
- `src/notifier.py`: Sistem pengiriman sinyal ke terminal/berkas.
- `src/scheduler.py`: Pengatur jadwal operasional bot.

## ⚠️ Disclaimer
Trading saham memiliki risiko finansial yang tinggi. Bot ini dibuat untuk tujuan edukasi dan alat bantu analisis. Selalu lakukan analisis mandiri (DYOR) sebelum mengambil keputusan investasi. Pengembang tidak bertanggung jawab atas kerugian yang mungkin terjadi.
