# BrasilSim MVP - Guia de Instalação

## 🚀 Opções de Instalação

### 1. Instalação Simples (Desenvolvimento)
### 2. Instalação com Docker
### 3. Instalação em Produção (VPS/Servidor)
### 4. Deploy em Plataformas Cloud

---

## 1. 📦 Instalação Simples (Desenvolvimento)

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Git (opcional)

### Passo a Passo

```bash
# 1. Baixe e extraia o projeto
# (ou clone se estiver no Git: git clone <repo>)
cd brasilsim-v3

# 2. Crie ambiente virtual (RECOMENDADO)
python -m venv venv

# 3. Ative o ambiente virtual
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Configure variáveis de ambiente (opcional)
cp .env.example .env
# Edite o arquivo .env conforme necessário

# 6. Execute o servidor
cd src
python main.py
```

### Acesso
- **Interface**: http://localhost:5002/static/index.html
- **API**: http://localhost:5002/api/

---

## 2. 🐳 Instalação com Docker

### Pré-requisitos
- Docker
- Docker Compose

### Desenvolvimento com Docker

```bash
# 1. Clone/extraia o projeto
cd brasilsim-v3

# 2. Execute com Docker Compose
docker-compose up -d

# 3. Verifique os logs
docker-compose logs -f brasilsim
```

### Produção com Docker

```bash
# 1. Build da imagem
docker build -t brasilsim:latest .

# 2. Execute o container
docker run -d \
  --name brasilsim \
  -p 5002:5002 \
  -e FLASK_ENV=production \
  -e SECRET_KEY=sua_chave_secreta_aqui \
  brasilsim:latest
```

---

## 3. 🖥️ Instalação em Produção (VPS/Servidor)

### Pré-requisitos
- Ubuntu 20.04+ (ou similar)
- Python 3.8+
- Nginx
- Supervisor (opcional)

### Passo a Passo Completo

#### 3.1. Preparar o Servidor

```bash
# Atualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar dependências
sudo apt install -y python3 python3-pip python3-venv nginx supervisor git

# Criar usuário para a aplicação
sudo useradd -m -s /bin/bash brasilsim
sudo su - brasilsim
```

#### 3.2. Instalar a Aplicação

```bash
# Como usuário brasilsim
cd /home/brasilsim

# Baixar/extrair o projeto
# (copie os arquivos para /home/brasilsim/brasilsim-v3)

cd brasilsim-v3

# Criar ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp .env.example .env
nano .env  # Edite conforme necessário
```

#### 3.3. Configurar Gunicorn

```bash
# Testar Gunicorn
gunicorn -c gunicorn.conf.py wsgi:app

# Se funcionou, pare com Ctrl+C
```

#### 3.4. Configurar Supervisor

```bash
# Como root
sudo nano /etc/supervisor/conf.d/brasilsim.conf
```

Conteúdo do arquivo:
```ini
[program:brasilsim]
command=/home/brasilsim/brasilsim-v3/venv/bin/gunicorn -c gunicorn.conf.py wsgi:app
directory=/home/brasilsim/brasilsim-v3
user=brasilsim
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/brasilsim.log
environment=PATH="/home/brasilsim/brasilsim-v3/venv/bin"
```

```bash
# Recarregar supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start brasilsim
sudo supervisorctl status brasilsim
```

#### 3.5. Configurar Nginx

```bash
# Criar configuração do site
sudo nano /etc/nginx/sites-available/brasilsim
```

Conteúdo do arquivo:
```nginx
server {
    listen 80;
    server_name seu_dominio.com;  # Substitua pelo seu domínio

    location / {
        proxy_pass http://127.0.0.1:5002;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Servir arquivos estáticos diretamente
    location /static/ {
        alias /home/brasilsim/brasilsim-v3/src/static/;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

```bash
# Ativar o site
sudo ln -s /etc/nginx/sites-available/brasilsim /etc/nginx/sites-enabled/
sudo nginx -t  # Testar configuração
sudo systemctl reload nginx
```

#### 3.6. SSL com Let's Encrypt (Opcional)

```bash
# Instalar Certbot
sudo apt install certbot python3-certbot-nginx

# Obter certificado SSL
sudo certbot --nginx -d seu_dominio.com

# Testar renovação automática
sudo certbot renew --dry-run
```

---

## 4. ☁️ Deploy em Plataformas Cloud

### 4.1. Heroku

```bash
# 1. Instalar Heroku CLI
# 2. Login
heroku login

# 3. Criar app
heroku create brasilsim-app

# 4. Configurar variáveis
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=sua_chave_secreta

# 5. Deploy
git add .
git commit -m "Deploy inicial"
git push heroku main
```

Crie um arquivo `Procfile`:
```
web: gunicorn -c gunicorn.conf.py wsgi:app
```

### 4.2. DigitalOcean App Platform

1. Conecte seu repositório Git
2. Configure as variáveis de ambiente
3. Defina o comando de build: `pip install -r requirements.txt`
4. Defina o comando de run: `gunicorn -c gunicorn.conf.py wsgi:app`

### 4.3. AWS EC2

Similar à instalação em VPS, mas usando uma instância EC2.

### 4.4. Google Cloud Run

```bash
# 1. Build da imagem
gcloud builds submit --tag gcr.io/PROJECT_ID/brasilsim

# 2. Deploy
gcloud run deploy --image gcr.io/PROJECT_ID/brasilsim --platform managed
```

---

## 🔧 Configurações Avançadas

### Banco de Dados PostgreSQL

```bash
# Instalar PostgreSQL
sudo apt install postgresql postgresql-contrib

# Criar banco e usuário
sudo -u postgres psql
CREATE DATABASE brasilsim;
CREATE USER brasilsim WITH PASSWORD 'senha_segura';
GRANT ALL PRIVILEGES ON DATABASE brasilsim TO brasilsim;
\q

# Atualizar .env
DATABASE_URL=postgresql://brasilsim:senha_segura@localhost:5432/brasilsim
```

### Redis para Cache (Opcional)

```bash
# Instalar Redis
sudo apt install redis-server

# Configurar no .env
REDIS_URL=redis://localhost:6379/0
```

### Monitoramento

```bash
# Instalar htop para monitoramento
sudo apt install htop

# Ver logs
sudo tail -f /var/log/brasilsim.log
sudo supervisorctl tail -f brasilsim
```

---

## 🛠️ Solução de Problemas

### Problemas Comuns

1. **Erro de permissão**
   ```bash
   sudo chown -R brasilsim:brasilsim /home/brasilsim/brasilsim-v3
   ```

2. **Porta já em uso**
   ```bash
   sudo lsof -i :5002
   sudo kill -9 PID
   ```

3. **Dependências faltando**
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```

4. **Banco de dados não inicializa**
   ```bash
   cd src
   python -c "from main import db; db.create_all()"
   ```

### Logs Úteis

```bash
# Logs do Supervisor
sudo supervisorctl tail -f brasilsim

# Logs do Nginx
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log

# Logs da aplicação
tail -f /var/log/brasilsim.log
```

---

## 📞 Suporte

Se encontrar problemas:

1. Verifique os logs de erro
2. Confirme que todas as dependências estão instaladas
3. Verifique as configurações de firewall/portas
4. Teste localmente primeiro

---

## ✅ Verificação da Instalação

Após a instalação, teste:

1. **Interface Web**: Acesse a URL e crie um estado
2. **API**: Teste `curl http://seu_servidor/api/states`
3. **Funcionalidades**: Crie estado, avance ciclos, tome decisões
4. **Performance**: Monitore uso de CPU/memória

**Instalação bem-sucedida = BrasilSim funcionando! 🎉**

