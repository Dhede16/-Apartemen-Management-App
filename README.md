# 🏢 Apartemen Management App

> Aplikasi manajemen apartemen berbasis Python yang terintegrasi dengan database MySQL melalui XAMPP.  
> Dibuat sebagai Tugas Mata Kuliah Database.

---

## 📋 Deskripsi

**Apartemen Management App** adalah aplikasi desktop berbasis Python yang dirancang untuk memudahkan pengelolaan data apartemen. Aplikasi ini mengelola data penghuni, unit apartemen, pembayaran, serta informasi lain yang berkaitan dengan operasional apartemen — semuanya tersimpan secara terstruktur dalam database MySQL (XAMPP).

---

## ✨ Fitur Utama

- 📌 Manajemen data penghuni (CRUD)
- 🏠 Manajemen unit apartemen
- 💳 Pencatatan pembayaran sewa
- 🗄️ Integrasi database MySQL via XAMPP
- 🖥️ Antarmuka berbasis GUI (Tkinter)

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Keterangan |
|-----------|------------|
| Python 3.x | Bahasa pemrograman utama |
| MySQL | Database penyimpanan data |
| XAMPP | Server lokal untuk MySQL |
| Tkinter | Library GUI bawaan Python |
| mysql-connector-python | Koneksi Python ke MySQL |

---

## 📁 Struktur Proyek

```
-Apartemen-Management-App/
├── main.py          # Entry point aplikasi
├── Script/          # Modul-modul aplikasi (halaman & logika)
├── img/             # Aset gambar untuk UI
└── README.md        # Dokumentasi proyek
```

---

## ⚙️ Prasyarat

Sebelum menjalankan aplikasi, pastikan sudah terinstall:

- [Python 3.x](https://www.python.org/downloads/)
- [XAMPP](https://www.apachefriends.org/) (untuk menjalankan MySQL)
- Library Python:
  ```
  mysql-connector-python
  ```

---

## 🚀 Cara Menjalankan

### 1. Clone repository ini
```bash
git clone https://github.com/Dhede16/-Apartemen-Management-App.git
cd -Apartemen-Management-App
```

### 2. Install dependensi
```bash
pip install mysql-connector-python
```

### 3. Jalankan XAMPP
- Buka **XAMPP Control Panel**
- Aktifkan modul **Apache** dan **MySQL**

### 4. Buat database
- Buka browser, akses `http://localhost/phpmyadmin`
- Buat database baru (sesuaikan dengan nama yang digunakan di kode)
- Import file SQL jika tersedia di folder `Script/`

### 5. Jalankan aplikasi
```bash
python main.py
```

---

## 🗃️ Konfigurasi Database

Pastikan konfigurasi koneksi database di dalam kode sudah sesuai:

```python
host     = "localhost"
user     = "root"
password = ""         # Default XAMPP (kosong)
database = "apartemen_db"
```


## 👤 Author

**Dhede16**  
📌 [GitHub Profile](https://github.com/Dhede16)

---

## 📝 Lisensi

Proyek ini dibuat untuk keperluan akademik — Tugas Mata Kuliah Database.

---

> 💡 *Jika menemukan bug atau ingin berkontribusi, silakan buat Issue atau Pull Request.*
