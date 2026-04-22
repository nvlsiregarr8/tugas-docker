from flask import Flask
import redis
import os

app = Flask(__name__)

# Koneksi ke Redis (nama service di docker-compose)
r = redis.Redis(host='redis', port=6379)

@app.route('/')
def index():
    # Tambah counter setiap ada kunjungan
    count = r.incr('visit_count')
    return f'''
    <html>
    <body style="font-family:sans-serif; text-align:center; padding:50px">
        <h1>🐳 Halo dari Docker!</h1>
        <p>Aplikasi Flask + Redis + Nginx berjalan dengan baik.</p>
        <h2>Jumlah Kunjungan: {count}</h2>
        <p><small>Refresh halaman ini untuk menambah counter</small></p>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
