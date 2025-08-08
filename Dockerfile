# ------------------------------
# Build API (FastAPI)
# ------------------------------
FROM python:3.10-slim as api

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ /app
COPY site/ /site     

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


# ------------------------------
# Build NGINX (untuk serve HTML)
# ------------------------------
FROM nginx:alpine as html

# Salin seluruh isi folder site ke NGINX
COPY site/ /usr/share/nginx/html/

# Ganti konfigurasi NGINX jika perlu
COPY nginx.conf /etc/nginx/nginx.conf
