# Imagem da aplicação Álbum de Figurinhas (Django + Gunicorn)
FROM python:3.12-slim

# Python sem arquivos .pyc e com log aparecendo na hora no "docker compose logs"
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependências primeiro: aproveita o cache do build quando só o código muda
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código da aplicação
COPY . .

# Arquivos estáticos (CSS) vão para dentro da imagem.
# A SECRET_KEY aqui é só para o comando rodar no build; a de verdade vem do .env.
RUN SECRET_KEY=somente-para-o-build python manage.py collectstatic --noinput

# Usuário sem privilégios. A pasta media é onde ficam as imagens enviadas
# pelos usuários (ela será montada num volume nomeado).
RUN useradd --create-home app \
    && mkdir -p /app/media \
    && chown -R app:app /app/media
USER app

EXPOSE 8000

# O entrypoint prepara o banco (migrate, superusuário, dados iniciais)
# e depois executa o CMD (o Gunicorn).
ENTRYPOINT ["sh", "/app/entrypoint.sh"]
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--access-logfile", "-"]
