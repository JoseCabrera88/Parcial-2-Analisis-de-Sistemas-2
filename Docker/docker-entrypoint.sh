#!/bin/bash

# Script de entrada para el contenedor Docker
set -e

echo "🚀 Iniciando Sistema de Gestión de Biblioteca..."

# Función para esperar que PostgreSQL esté listo
wait_for_postgres() {
    echo "⏳ Esperando que PostgreSQL esté disponible..."
    
    while ! pg_isready -h db -p 5432 -U biblioteca_user -d biblioteca_db > /dev/null 2>&1; do
        echo "⏳ PostgreSQL no está listo aún, esperando..."
        sleep 2
    done
    
    echo "✅ PostgreSQL está listo!"
}

# Función para ejecutar migraciones
run_migrations() {
    echo "🔄 Ejecutando migraciones de base de datos..."
    
    # Verificar si alembic está configurado
    if [ -f "/app/alembic.ini" ]; then
        cd /app
        
        # Ejecutar migraciones
        alembic upgrade head
        
        if [ $? -eq 0 ]; then
            echo "✅ Migraciones ejecutadas correctamente"
        else
            echo "❌ Error al ejecutar migraciones"
            exit 1
        fi
    else
        echo "⚠️ Archivo alembic.ini no encontrado, saltando migraciones"
    fi
}

# Función para iniciar la aplicación
start_application() {
    echo "🎯 Iniciando aplicación FastAPI..."
    cd /app
    exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --log-level info
}

# Función principal
main() {
    echo "📚 Sistema de Gestión de Biblioteca - Docker Container"
    echo "=================================================="
    
    # Esperar que PostgreSQL esté listo
    wait_for_postgres
    
    # Ejecutar migraciones
    run_migrations
    
    # Dar un momento para que todo se establezca
    sleep 2
    
    # Iniciar la aplicación
    start_application
}

# Manejar señales de terminación
trap 'echo "🛑 Cerrando aplicación..."; exit 0' SIGTERM SIGINT

# Ejecutar función principal
main