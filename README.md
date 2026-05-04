# Raafi Coffee Atelier - Modern Coffee LocalStack App

Aplikasi sederhana bertema **Modern Coffee Shop** dengan UI elegan dan integrasi 3 service AWS yang dijalankan secara lokal menggunakan **LocalStack**.

Repository GitHub target:

```text
https://github.com/raafiprawiras/project-localstack
```

## Fitur Aplikasi

- Customer page untuk melihat menu dan membuat order kopi.
- Admin login sederhana.
- Admin dashboard untuk melihat statistik, order, dan antrean barista.
- Tambah menu langsung dari website.
- Order coffee masuk ke DynamoDB dan SQS.
- Barista queue diproses dari SQS.
- Receipt digital dibuat dalam format JSON dan disimpan ke S3.

## Services LocalStack yang Digunakan

| Service | Fungsi |
|---|---|
| DynamoDB | Menyimpan admin user, menu, dan order |
| SQS | Menyimpan antrean order barista |
| S3 | Menyimpan receipt digital |

## Akun Admin Default

```text
Username: admin
Password: admin123
```

## Cara Menjalankan di Localhost Docker

Pastikan Docker Desktop sudah berjalan.

```bash
docker compose down
docker compose up --build
```

Buka aplikasi:

```text
http://localhost:5000
```

LocalStack berjalan di:

```text
http://localhost:4566
```

## Cara Menggunakan Aplikasi

1. Buka `http://localhost:5000`.
2. Pilih menu kopi di halaman Customer.
3. Isi nama customer, quantity, dan catatan.
4. Klik **Order Coffee**.
5. Order masuk ke DynamoDB dan SQS.
6. Login admin di menu **Admin Login**.
7. Gunakan akun `admin / admin123`.
8. Di dashboard admin, klik **Process Next Barista Queue**.
9. Status order berubah menjadi `READY`.
10. Receipt digital tersimpan di S3 dan bisa dilihat dari halaman receipt.

## Menambah Menu dari Website

1. Login admin.
2. Buka Admin Dashboard.
3. Isi form **Tambah Menu**.
4. Klik **Tambah Menu**.
5. Menu langsung tersimpan di DynamoDB dan muncul di Customer Page.

## File Penting

```text
app.py                 -> logic utama Flask dan route aplikasi
aws_clients.py         -> koneksi boto3 ke LocalStack
init_resources.py      -> membuat DynamoDB table, SQS queue, S3 bucket, dan seed data
templates/             -> frontend HTML
static/style.css       -> desain UI elegan
requirements.txt       -> dependency Python
docker-compose.yml     -> container Flask app + LocalStack
Dockerfile             -> build image aplikasi Flask
```

## Troubleshooting

### Port 4566 sudah dipakai

Jika muncul error `port is already allocated`, hentikan container LocalStack lama:

```bash
docker ps
docker stop localstack
```

Lalu jalankan ulang:

```bash
docker compose up --build
```

### Rebuild dari awal

```bash
docker compose down
docker compose build --no-cache
docker compose up
```

## Upload ke GitHub

Jalankan dari folder project:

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

Jika repository lama sudah ada, gunakan:

```bash
git remote set-url origin https://github.com/raafiprawiras/project-localstack.git
git push
```
