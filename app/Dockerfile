# Gunakan Python Alpine (ringan)
FROM python:3.11-alpine

# Buat user non-root (best practice keamanan)
RUN addgroup -g 1001 -S appgroup && \
    adduser -S appuser -u 1001 -G appgroup

# Set direktori kerja
WORKDIR /app

# Copy requirements dulu (manfaatkan layer caching)
COPY requirements.txt .

# Install dependencies + hapus cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Ganti ke user non-root
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
