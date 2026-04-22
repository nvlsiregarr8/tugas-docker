# Tugas Docker - Flask + Redis + Nginx

Aplikasi web sederhana dengan counter kunjungan menggunakan Docker Compose.

## Cara Menjalankan

```bash
docker compose up -d
```

Lalu buka browser dan akses: http://localhost

## Cara Menghentikan

```bash
docker compose down
```

## Stack
- **Flask** - Aplikasi web Python
- **Redis** - Penyimpan data counter
- **Nginx** - Reverse proxy
