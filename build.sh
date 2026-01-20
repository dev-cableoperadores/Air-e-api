#!/usr/bin/env bash
# Salir si hay un error
set -o errexit

pip install -r requirements.txt

# Recopilar archivos estáticos (importante para el panel de admin)
python manage.py collectstatic --no-input

# Ejecutar migraciones
python manage.py migrate