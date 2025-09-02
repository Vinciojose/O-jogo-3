#!/usr/bin/env python3
"""
BrasilSim MVP - WSGI Entry Point

Este arquivo é usado para executar a aplicação em servidores de produção
como Gunicorn, uWSGI, ou Apache mod_wsgi.

Uso com Gunicorn:
    gunicorn --bind 0.0.0.0:5002 wsgi:app

Uso com uWSGI:
    uwsgi --http :5002 --wsgi-file wsgi.py --callable app
"""

import os
import sys
from pathlib import Path

# Adiciona o diretório src ao Python path
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

# Importa a aplicação Flask
from main import app

# Configurações específicas para produção
if __name__ != "__main__":
    # Configurações quando executado via WSGI
    app.config['DEBUG'] = False
    
    # Carrega variáveis de ambiente se disponível
    env_file = project_root / ".env"
    if env_file.exists():
        from dotenv import load_dotenv
        load_dotenv(env_file)

# Para compatibilidade com diferentes servidores WSGI
application = app

if __name__ == "__main__":
    # Execução direta para testes
    app.run(host='0.0.0.0', port=5002, debug=True)

