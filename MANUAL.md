# Manual Penggunaan - Raafi Coffee Atelier

## 1. Deskripsi Aplikasi

Raafi Coffee Atelier adalah aplikasi Coffee Shop modern berbasis Flask yang berjalan di localhost menggunakan Docker Compose dan LocalStack. Aplikasi ini menggunakan tiga layanan cloud emulator: DynamoDB, SQS, dan S3.

Link kode GitHub:

```text
https://github.com/raafiprawiras/project-localstack
```

## 2. Service Cloud yang Digunakan

1. DynamoDB: menyimpan data admin, menu, dan order customer.
2. SQS: menyimpan antrean order untuk diproses barista.
3. S3: menyimpan receipt digital setelah order selesai.

## 3. Cara Menjalankan

Pastikan Docker Desktop aktif, lalu buka terminal di folder project:

```bash
cd C:/python/modern-coffee-localstack
docker compose up --build
```

Buka aplikasi di browser:

```text
http://localhost:5000
```

## 4. Alur Customer

1. Buka halaman utama.
2. Pilih menu kopi.
3. Isi nama customer, jumlah pesanan, dan catatan.
4. Klik Order Coffee.
5. Order masuk ke DynamoDB dan dikirim ke SQS sebagai antrean barista.
6. Customer dapat membuka halaman receipt. Jika belum diproses, receipt S3 belum tersedia.

## 5. Alur Admin

Login admin:

```text
Username: admin
Password: admin123
```

Setelah login, admin dapat:

1. Melihat dashboard dan statistik order.
2. Menambahkan menu baru langsung dari website.
3. Melihat antrean order barista.
4. Klik Process Next Barista Queue untuk memproses order dari SQS.
5. Setelah diproses, status order menjadi READY dan receipt JSON tersimpan di S3.

## 6. Upload GitHub

Buat repository GitHub kosong dengan nama:

```text
modern-coffee-localstack
```

Lalu jalankan:

```bash
git init
git config user.name "raafiprawiras"
git config user.email "raafiprawiras@gmail.com"
git add .
git commit -m "Initial commit - complete coffee shop LocalStack app"
git branch -M main
git remote add origin https://github.com/raafiprawiras/project-localstack.git
git push -u origin main
```

Jika diminta password saat push, gunakan Personal Access Token GitHub, bukan password biasa.

## 7. Digunakan Orang Lain di Localhost

Orang lain cukup menjalankan:

```bash
git clone https://github.com/raafiprawiras/project-localstack.git
cd project-localstack
docker compose up --build
```

Lalu buka:

```text
http://localhost:5000
```
