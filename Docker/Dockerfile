# Dockerfile para la aplicación FastAPI
FROM python:3.11-slim

# Información del mantenedor
LABEL maintainer="Equipo de Desarrollo <desarrollo@biblioteca.edu>"
LABEL description="Sistema de Gestión de Biblioteca - API REST con FastAPI"

# Variables de entorno
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app

# Crear usuario no-root para seguridad
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    postgresql-client \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Establecer directorio de trabajo
WORKDIR /app

# Copiar y instalar dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt


# Copiar código de la aplicación y archivos de migración
COPY app/ /app/app/
COPY alembic/ /app/alembic/
COPY alembic/script.py.mako /app/alembic/script.py.mako
COPY alembic.ini /app/alembic.ini
COPY Docker/docker-entrypoint.sh /app/Docker/docker-entrypoint.sh

# Crear directorios necesarios y cambiar permisos
RUN mkdir -p /app/logs && \
    chmod +x /app/Docker/docker-entrypoint.sh && \
    chown -R appuser:appuser /app

# Cambiar al usuario no-root
USER appuser

# Exponer puerto
EXPOSE 8000

# Comando por defecto
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]