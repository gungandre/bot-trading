# IHSG AI Trading Bot 🚀

Bot trading berbasis Python yang terintegrasi dengan **Gemma 4** (via Ollama) dan **OpenClaw** untuk analisis teknikal saham Indonesia (IHSG) secara cerdas dan otomatis.

## 📋 Fitur Utama
- **AI Analysis**: Analisis naratif mendalam menggunakan model Gemma 4 lokal.
- **Technical Indicators**: Perhitungan otomatis RSI (14), SMA (20), dan SMA (50).
- **Dual Mode Interface**: Gunakan Terminal (CLI) atau Telegram (via OpenClaw).
- **Fast Scan**: Mode tanpa AI untuk hasil instan dalam hitungan detik.
- **Automation**: Penjadwalan otomatis sesuai jam bursa IHSG.

---

## 🛠️ Cara Instalasi & Persiapan

1. **Clone & Masuk ke Folder**
   ```bash
   cd /Users/gungandre/Desktop/testing
   ```

2. **Instal Dependensi**
   ```bash
   pip install -r requirements.txt
   ```

3. **Persiapan AI (Ollama)**
   - Pastikan [Ollama](https://ollama.com/) sudah terinstall dan berjalan.
   - Download model Gemma 4:
     ```bash
     ollama pull gemma4:e4b
     ```

4. **Konfigurasi `.env`**
   Pastikan file `.env` sudah sesuai (terutama daftar saham `TICKERS`).

---

## 💻 Cara Penggunaan (Terminal/CLI)

Gunakan perintah berikut langsung di terminal Anda:

### 1. Mode Cerdas (Dengan AI - Butuh ~4 Menit)
Cocok untuk analisis mendalam di akhir hari atau sebelum beli saham.
- **Cek satu saham**: `python3 cli_trading.py check BBCA`
- **Scan semua saham**: `python3 cli_trading.py scan`
- **Analisis Portofolio**: `python3 cli_trading.py portfolio`

### 2. Mode Instan (Tanpa AI - Super Cepat)
Cocok untuk pengecekan cepat saat jam bursa sedang berlangsung.
- **Cek saham cepat**: `python3 cli_trading.py check BBCA --no-ai`
- **Scan semua saham cepat**: `python3 cli_trading.py scan --no-ai`
- **Status terakhir (Cache)**: `python3 cli_trading.py status`

---

## 📱 Cara Penggunaan (Telegram)

Jika OpenClaw Anda sudah berjalan, Anda bisa chat langsung ke bot Telegram:

- **Perintah Natural**: "Cek saham BBCA", "Gimana kabar TLKM hari ini?", "Scan portofolio saya".
- **Perintah Paksa (Shell)**: 
  `Jalankan command terminal ini: cd /Users/gungandre/Desktop/testing && python3 cli_trading.py check BBCA --no-ai`

> **Catatan**: Jika di dalam Grup Telegram, Anda mungkin perlu **mention** bot terlebih dahulu.

---

## ⏰ Otomatisasi (Scheduler)
Untuk menjalankan bot secara otomatis setiap 15-30 menit selama jam bursa:
```bash
python3 main.py
```

---

## ⚙️ Ringkasan Command CLI
| Command | Deskripsi |
| :--- | :--- |
| `check [TICKER]` | Analisis mendalam satu saham (contoh: BBCA, ASII) |
| `scan` | Scan semua daftar pantau di `.env` |
| `portfolio` | Ringkasan kondisi pasar secara keseluruhan |
| `status` | Lihat hasil scan terakhir tanpa panggil API lagi |
| `tickers` | Lihat daftar saham yang sedang dipantau |
| `ai-status` | Cek apakah Ollama/Gemma4 siap digunakan |

---
*Disclaimer: Investasi saham memiliki risiko. Bot ini adalah alat bantu analisis teknikal, bukan jaminan keuntungan. Gunakan dengan bijak (DYOR).*
