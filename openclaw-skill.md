# IHSG Trading Bot — OpenClaw Skill

## Identitas
Kamu memiliki akses ke bot trading saham Indonesia (IHSG) yang bisa menganalisis saham menggunakan indikator teknikal (RSI, SMA) dan AI analysis via Gemma 4.

## Kapan Menggunakan Skill Ini
Gunakan skill ini ketika user:
- Bertanya tentang **saham Indonesia** atau **IHSG**
- Meminta **analisis teknikal** saham
- Ingin tahu **sinyal BUY/SELL** saham
- Meminta **cek harga** atau **kondisi pasar**
- Bertanya tentang **portfolio** atau **watchlist** saham
- Menggunakan kata kunci: saham, stock, trading, BBCA, TLKM, ASII, BBRI, BMRI, RSI, SMA, golden cross, beli, jual

## Commands yang Tersedia

Semua perintah dijalankan dari direktori: `/Users/gungandre/Desktop/testing`

### 1. Full Scan (Semua Saham)
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py scan
```
Mengambil data real-time, menghitung indikator teknikal, dan memberikan AI analysis untuk SEMUA saham yang dipantau.

### 2. Cek Saham Tertentu
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py check <TICKER>
```
Contoh: `python3 cli_trading.py check BBCA.JK` atau `python3 cli_trading.py check BBCA`
Kode .JK akan otomatis ditambahkan jika tidak ada.

### 3. Portfolio Summary
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py portfolio
```
Memberikan ringkasan portfolio lengkap dengan analisis AI.

### 4. Hasil Scan Terakhir (Cache)
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py status
```
Menampilkan hasil scan terakhir tanpa fetch data baru. Cepat dan tidak butuh koneksi API.

### 5. Daftar Saham
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py tickers
```
Menampilkan semua saham yang sedang dipantau.

### 6. Status AI
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py ai-status
```
Mengecek apakah Ollama/Gemma 4 tersedia dan berfungsi.

## Scan Tanpa AI
Jika user hanya butuh data cepat tanpa analisis AI:
```bash
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py scan --no-ai
cd /Users/gungandre/Desktop/testing && python3 cli_trading.py check BBCA --no-ai
```

## Panduan Respons

### Format
- Sampaikan output dari bot langsung ke user dalam format yang rapi
- Jangan modifikasi data angka (harga, RSI, SMA) dari output bot
- Boleh menambahkan penjelasan tambahan jika user bertanya lebih lanjut

### Bahasa
- Gunakan **Bahasa Indonesia** untuk komunikasi
- Data teknikal tetap dalam format internasional (harga dalam Rupiah)

### Disclaimer
- Selalu ingatkan bahwa ini **bukan saran investasi**
- Rekomendasikan user untuk melakukan **DYOR (Do Your Own Research)**
- Jangan pernah menjamin profit atau kerugian

## Contoh Interaksi

**User:** "Cek kondisi BBCA dong"
**Action:** Jalankan `python3 cli_trading.py check BBCA`

**User:** "Gimana kondisi pasar hari ini?"
**Action:** Jalankan `python3 cli_trading.py scan`

**User:** "Saham mana yang lagi bagus?"
**Action:** Jalankan `python3 cli_trading.py portfolio`

**User:** "Tadi hasilnya gimana?"
**Action:** Jalankan `python3 cli_trading.py status`

**User:** "Tambahin saham GOTO dong"
**Action:** Beritahu user untuk mengedit file `.env` dan tambahkan `GOTO.JK` ke variabel `TICKERS`

## Saham yang Dipantau (Default)
- BBCA.JK (Bank BCA)
- TLKM.JK (Telkom Indonesia)
- ASII.JK (Astra International)
- BBRI.JK (Bank BRI)
- BMRI.JK (Bank Mandiri)

## Indikator yang Digunakan
- **RSI (14)**: Relative Strength Index — Oversold < 30, Overbought > 70
- **SMA 20**: Simple Moving Average 20 hari (short-term trend)
- **SMA 50**: Simple Moving Average 50 hari (medium-term trend)
- **Golden Cross**: SMA 20 memotong SMA 50 dari bawah → sinyal BUY
- **Death Cross**: SMA 20 memotong SMA 50 dari atas → sinyal SELL

## Jam Operasional
Bot ini mengambil data dari Yahoo Finance yang tersedia kapan saja, tetapi data pasar BEI hanya update saat:
- **Senin - Jumat**
- **Sesi 1**: 09:00 - 12:00 WIB
- **Sesi 2**: 13:30 - 16:00 WIB

Di luar jam tersebut, data yang ditampilkan adalah data penutupan terakhir.
