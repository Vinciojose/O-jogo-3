#!/bin/bash

# BrasilSim MVP - Script de Inicialização
# Este script automatiza a instalação e execução do BrasilSim

set -e  # Parar em caso de erro

echo "🇧🇷 BrasilSim MVP - Iniciando instalação..."

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Função para imprimir mensagens coloridas
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCESSO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[AVISO]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERRO]${NC} $1"
}

# Verificar se Python está instalado
check_python() {
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "Python $PYTHON_VERSION encontrado"
    else
        print_error "Python 3 não encontrado. Instale Python 3.8+ primeiro."
        exit 1
    fi
}

# Verificar se pip está instalado
check_pip() {
    if command -v pip3 &> /dev/null; then
        print_success "pip3 encontrado"
    else
        print_error "pip3 não encontrado. Instale pip primeiro."
        exit 1
    fi
}

# Criar ambiente virtual
create_venv() {
    if [ ! -d "venv" ]; then
        print_status "Criando ambiente virtual..."
        python3 -m venv venv
        print_success "Ambiente virtual criado"
    else
        print_warning "Ambiente virtual já existe"
    fi
}

# Ativar ambiente virtual
activate_venv() {
    print_status "Ativando ambiente virtual..."
    source venv/bin/activate
    print_success "Ambiente virtual ativado"
}

# Instalar dependências
install_dependencies() {
    print_status "Instalando dependências..."
    pip install -r requirements.txt
    print_success "Dependências instaladas"
}

# Configurar ambiente
setup_environment() {
    if [ ! -f ".env" ]; then
        print_status "Criando arquivo de configuração..."
        cp .env.example .env
        print_warning "Edite o arquivo .env com suas configurações"
    else
        print_warning "Arquivo .env já existe"
    fi
}

# Inicializar banco de dados
init_database() {
    print_status "Inicializando banco de dados..."
    cd src
    python -c "
from main import app, db
with app.app_context():
    db.create_all()
    print('✅ Banco de dados inicializado')
"
    cd ..
    print_success "Banco de dados pronto"
}

# Executar servidor
run_server() {
    print_status "Iniciando servidor BrasilSim..."
    echo ""
    print_success "🎮 BrasilSim MVP está rodando!"
    print_success "📱 Interface: http://localhost:5002/static/index.html"
    print_success "🔌 API: http://localhost:5002/api/"
    echo ""
    print_warning "Pressione Ctrl+C para parar o servidor"
    echo ""
    
    cd src
    python main.py
}

# Menu principal
show_menu() {
    echo ""
    echo "🇧🇷 BrasilSim MVP - Menu de Instalação"
    echo "=================================="
    echo "1) Instalação completa (recomendado)"
    echo "2) Apenas instalar dependências"
    echo "3) Apenas executar servidor"
    echo "4) Executar com Gunicorn (produção)"
    echo "5) Executar com Docker"
    echo "6) Sair"
    echo ""
    read -p "Escolha uma opção (1-6): " choice
    
    case $choice in
        1)
            full_install
            ;;
        2)
            install_only
            ;;
        3)
            run_only
            ;;
        4)
            run_production
            ;;
        5)
            run_docker
            ;;
        6)
            print_success "Até logo! 👋"
            exit 0
            ;;
        *)
            print_error "Opção inválida"
            show_menu
            ;;
    esac
}

# Instalação completa
full_install() {
    print_status "Iniciando instalação completa..."
    check_python
    check_pip
    create_venv
    activate_venv
    install_dependencies
    setup_environment
    init_database
    run_server
}

# Apenas instalar
install_only() {
    print_status "Instalando apenas dependências..."
    check_python
    check_pip
    create_venv
    activate_venv
    install_dependencies
    setup_environment
    init_database
    print_success "Instalação concluída! Execute './start.sh' e escolha opção 3 para rodar."
}

# Apenas executar
run_only() {
    if [ ! -d "venv" ]; then
        print_error "Ambiente virtual não encontrado. Execute a instalação primeiro."
        exit 1
    fi
    activate_venv
    run_server
}

# Executar em produção
run_production() {
    if [ ! -d "venv" ]; then
        print_error "Ambiente virtual não encontrado. Execute a instalação primeiro."
        exit 1
    fi
    
    activate_venv
    
    if ! command -v gunicorn &> /dev/null; then
        print_status "Instalando Gunicorn..."
        pip install gunicorn
    fi
    
    print_status "Iniciando servidor de produção..."
    print_success "🚀 BrasilSim MVP (Produção) rodando em http://localhost:5002"
    gunicorn -c gunicorn.conf.py wsgi:app
}

# Executar com Docker
run_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker não encontrado. Instale Docker primeiro."
        exit 1
    fi
    
    print_status "Construindo imagem Docker..."
    docker build -t brasilsim:latest .
    
    print_status "Executando container..."
    print_success "🐳 BrasilSim MVP (Docker) rodando em http://localhost:5002"
    docker run -p 5002:5002 brasilsim:latest
}

# Verificar argumentos da linha de comando
if [ $# -eq 0 ]; then
    show_menu
else
    case $1 in
        "install")
            full_install
            ;;
        "run")
            run_only
            ;;
        "production")
            run_production
            ;;
        "docker")
            run_docker
            ;;
        *)
            echo "Uso: $0 [install|run|production|docker]"
            echo "Ou execute sem argumentos para o menu interativo"
            exit 1
            ;;
    esac
fi

