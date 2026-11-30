#!/bin/sh
# Roda toda vez que o container "web" inicia, antes do Gunicorn.
set -e

echo ">> Aplicando migrações do banco..."
python manage.py migrate --noinput

if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    echo ">> Garantindo o usuário administrador..."
    python manage.py createsuperuser --noinput 2>/dev/null \
        && echo "   administrador '$DJANGO_SUPERUSER_USERNAME' criado" \
        || echo "   administrador já existe"
fi

echo ">> Carregando dados iniciais (só se o banco estiver vazio)..."
python manage.py seed --se-vazio

echo ">> Iniciando: $*"
exec "$@"
