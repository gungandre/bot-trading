# Laporan Riset & Dokumentasi Teknis: IHSG AI-Enhanced Trading Bot

**Github Link:** [https://github.com/gungandre/bot-trading](https://github.com/gungandre/bot-trading)

---

## Ringkasan Eksekutif
Laporan ini merangkum evolusi bot trading IHSG dari sistem otomasi berbasis aturan (*rule-based*) menjadi sistem cerdas yang terintegrasi dengan Kecerdasan Buatan (AI) lokal. Proyek ini menggabungkan penarikan data pasar real-time, logika indikator teknikal, dan kerangka kerja agen AI (**OpenClaw**) menggunakan model **Gemma 4** melalui **Ollama**. Bot ini kini mampu memberikan analisis deskriptif yang mendalam untuk mendukung pengambilan keputusan investasi secara otomatis melalui terminal maupun Telegram.

---

## 1. Arsitektur Sistem Yang Disempurnakan
Sistem kini terdiri dari lima lapisan utama yang bekerja secara harmonis:

- **Data Ingestion Layer**: Mengambil data harga real-time (OHLCV) dari Bursa Efek Indonesia melalui API Yahoo Finance (`yfinance`).
- **Technical Logic Engine**: Menghitung indikator teknikal (RSI 14, SMA 20, SMA 50) menggunakan Pandas untuk menghasilkan sinyal dasar (BUY/SELL/HOLD).
- **AI Advisor Layer (New)**: Mengintegrasikan model LLM lokal (**Gemma 4 e4b**) melalui Ollama. Lapisan ini menerima data teknikal mentah dan menghasilkan narasi analisis profesional dalam Bahasa Indonesia.
- **Agency Framework (OpenClaw)**: Berperan sebagai jembatan cerdas yang memungkinkan pengguna berinteraksi dengan bot melalui bahasa alami (NLP) di Telegram.
- **Interface Layer**: Antarmuka ganda melalui **CLI (Command Line Interface)** untuk penggunaan teknis dan **Telegram Bot** untuk pemantauan mobile.

---

## 2. Inovasi Teknologi AI Lokal
Pengembangan terbaru fokus pada integrasi AI tanpa ketergantungan pada cloud, memastikan privasi data dan biaya operasional nol:

- **Ollama & Gemma 4**: Digunakan sebagai mesin inferensi lokal. Model Gemma 4 (varian `e4b`) dipilih karena kemampuannya dalam melakukan penalaran (*reasoning*) sebelum memberikan jawaban.
- **Handling Reasoning Tokens**: Riset menemukan bahwa Gemma 4 menggunakan "thinking tokens" internal (~200+ token) sebelum menghasilkan teks output. Sistem disesuaikan dengan mengaktifkan mode `reasoning: true` dan meningkatkan `num_predict` pada konfigurasi model.
- **Latency Optimization**: Karena beban komputasi model besar di perangkat lokal, batas waktu koneksi (*timeout*) ditingkatkan menjadi 300 detik (5 menit) untuk memastikan analisis selesai sepenuhnya tanpa terpotong.

---

## 3. Fitur Utama & Antarmuka Pengguna
Bot kini mendukung dua mode operasional yang fleksibel:

### A. Command Line Interface (CLI)
Pengguna dapat menjalankan perintah langsung dari terminal dengan kontrol penuh:
- `python3 cli_trading.py scan`: Melakukan pemindaian pasar menyeluruh dengan analisis AI.
- `python3 cli_trading.py check [TICKER]`: Cek mendalam untuk satu saham tertentu.
- `python3 cli_trading.py scan --no-ai`: Mode super cepat (1-3 detik) untuk melihat indikator teknis saja.

### B. Integrasi OpenClaw & Telegram
Melalui OpenClaw, bot berubah menjadi asisten pribadi yang responsif:
- Pengguna dapat mengirim pesan "Cek saham BBCA" ke bot Telegram.
- OpenClaw akan mengeksekusi perintah shell bot trading, memproses outputnya, dan mengirimkan ringkasan rapi kembali ke pengguna.

---

## 4. Keamanan, Stabilitas & Deployment
Strategi infrastruktur untuk menjaga reliabilitas bot:

- **Konfigurasi Lingkungan**: Semua parameter sensitif (API Host, Model Name, Timeout) dikelola melalui `.env` untuk keamanan dan fleksibilitas.
- **Tolerance & Fallback**: Implementasi mekanisme *fallback* otomatis; jika Ollama tidak merespon atau lambat, skrip akan memberikan analisis teknikal murni agar pengguna tetap mendapatkan informasi harga terkini.
- **Logging & Audit**: Aktivitas AI dan bot dicatat secara detail di `bot.log` dan log gateway OpenClaw untuk melacak setiap keputusan atau kegagalan sistem.

---

## Kesimpulan & Rekomendasi
Integrasi AI lokal dengan bot trading IHSG ini membuktikan bahwa teknologi *Agentic Framework* dapat diterapkan secara efektif di pasar modal Indonesia. Sistem ini tidak lagi hanya memberikan angka, tetapi memberikan konteks dan alasan di balik sebuah sinyal trading.

**Rekomendasi Selanjutnya:**
1.  **Model Scaling**: Mempertimbangkan penggunaan `gemma4:e2b` jika membutuhkan respon yang lebih cepat dengan hardware yang terbatas.
2.  **Autonomous Integration**: Menambahkan kemampuan eksekusi simulasi (*paper trading*) untuk mengukur performa rekomendasi AI secara otomatis dalam jangka panjang.

---
*Disclaimer: Investasi saham memiliki risiko finansial yang tinggi. Analisis AI dan teknikal ini hanyalah alat bantu. Selalu lakukan riset mandiri (DYOR) sebelum mengambil keputusan investasi.*
