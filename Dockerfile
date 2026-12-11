FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del proyecto
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fuente
COPY . .

EXPOSE 5000

# Ejecutar aplicación con Gunicorn en producción
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
