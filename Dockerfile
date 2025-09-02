# BrasilSim MVP - Dockerfile
FROM python:3.11-slim

# Metadados
LABEL maintainer="BrasilSim Team"
LABEL description="Simulador Estadual Brasileiro - MVP"
LABEL version="1.0"

# Variáveis de ambiente
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production
ENV PORT=5002

# Diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements primeiro (para cache do Docker)
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código da aplicação
COPY . .

# Criar usuário não-root
RUN useradd --create-home --shell /bin/bash brasilsim
RUN chown -R brasilsim:brasilsim /app
USER brasilsim

# Expor porta
EXPOSE $PORT

# Comando de inicialização
CMD ["gunicorn", "-c", "gunicorn.conf.py", "wsgi:app"]

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:$PORT/api/states || exit 1

