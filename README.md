# 🎬 Video Looper Tool

Tool Python untuk melakukan looping video pendek menjadi lebih panjang sesuai kebutuhan.

**Tersedia dalam 2 versi:**
- 💻 **CLI Version** (`video_looper.py`) - Command-line interface
- 🖥️ **GUI Version** (`video_looper_gui.py`) - Graphical user interface

## ✨ Fitur

- ✅ Loop video dengan jumlah yang dapat disesuaikan
- ✅ Mendukung berbagai format video (MP4, MOV, AVI, dll)
- ✅ Proses cepat menggunakan stream copy (tanpa re-encoding)
- ✅ Interface command-line dan GUI yang mudah digunakan
- ✅ Informasi progress dan ukuran file output
- ✅ File browser untuk memilih video (GUI version)

## 📋 Requirements

- Python 3.x
- ffmpeg
- tkinter (untuk GUI version - biasanya sudah terinstall dengan Python)

## 🚀 Instalasi

### 1. Install ffmpeg

**Amazon Linux / RHEL:**
```bash
sudo dnf install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

### 2. Install tkinter (untuk GUI version)

**Amazon Linux / RHEL:**
```bash
sudo dnf install python3-tkinter
```

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**macOS:**
tkinter biasanya sudah terinstall dengan Python

**Windows:**
tkinter biasanya sudah terinstall dengan Python

### 3. Download Tool

Tool ini sudah siap digunakan, tidak perlu instalasi package Python tambahan.

## 💻 Cara Penggunaan

### 🖥️ GUI Version (Recommended untuk Pemula)

Jalankan aplikasi GUI:
```bash
python video_looper_gui.py
```

**Langkah-langkah:**
1. Klik tombol **"Browse..."** di bagian "File Video Input" untuk memilih video
2. Atur **jumlah loop** yang diinginkan (1-100)
3. (Opsional) Klik **"Browse..."** di bagian "File Output" untuk menentukan lokasi dan nama file output
4. Klik tombol **"🚀 Proses Video"**
5. Tunggu hingga proses selesai

**Fitur GUI:**
- 📁 File browser untuk memilih video dengan mudah
- 🔄 Spinbox untuk mengatur jumlah loop
- 📊 Progress bar dan status real-time
- ✅ Notifikasi ketika proses selesai
- 💡 Auto-generate nama file output

### 💻 CLI Version (Command Line)

#### Syntax Dasar

```bash
python video_looper.py <input_file> -l <jumlah_loop> [-o <output_file>]
```

### Contoh Penggunaan

**1. Loop video 5 kali (output otomatis):**
```bash
python video_looper.py video_pendek.mp4 -l 5
```
Output: `video_pendek_looped.mp4`

**2. Loop video 10 kali dengan nama output custom:**
```bash
python video_looper.py input.mp4 -l 10 -o video_panjang.mp4
```

**3. Loop video 3 kali:**
```bash
python video_looper.py clip.mov -l 3 -o result.mp4
```

### Parameter

- `input_file` (required): File video yang akan di-loop
- `-l, --loop` (required): Jumlah loop yang diinginkan
- `-o, --output` (optional): Nama file output (default: `input_looped.mp4`)

## 📖 Help

Untuk melihat bantuan lengkap:
```bash
python video_looper.py --help
```

## 🎯 Contoh Use Case

### Membuat video 1 menit dari clip 10 detik
```bash
python video_looper.py clip_10detik.mp4 -l 6 -o video_1menit.mp4
```

### Membuat video background loop untuk presentasi
```bash
python video_looper.py background.mp4 -l 20 -o background_long.mp4
```

## ⚙️ Cara Kerja

Tool ini menggunakan ffmpeg dengan metode concat untuk menggabungkan video yang sama berulang kali. Proses ini menggunakan stream copy (`-c copy`) sehingga:
- ✅ Sangat cepat (tidak ada re-encoding)
- ✅ Tidak ada loss kualitas
- ✅ Ukuran file proporsional dengan jumlah loop

## 🔧 Troubleshooting

### Error: ffmpeg tidak ditemukan
Install ffmpeg sesuai sistem operasi Anda (lihat bagian Instalasi)

### Error: No module named 'tkinter' (GUI version)
Install tkinter:
- Amazon Linux: `sudo dnf install python3-tkinter`
- Ubuntu/Debian: `sudo apt-get install python3-tk`

### GUI tidak muncul di server/headless system
Gunakan CLI version (`video_looper.py`) untuk sistem tanpa display

### Error: File tidak ditemukan
Pastikan path ke file video input benar

### Video output tidak bisa diputar
Coba gunakan format output yang berbeda (misalnya `.mp4`)

## 📝 Catatan

- Ukuran file output akan menjadi sekitar `ukuran_input × jumlah_loop`
- Proses tidak melakukan re-encoding, jadi kualitas tetap sama
- Mendukung semua format video yang didukung oleh ffmpeg

## 📄 License

MIT License - Bebas digunakan untuk keperluan apapun

## 🤝 Kontribusi

Silakan buat issue atau pull request untuk perbaikan dan fitur baru!
