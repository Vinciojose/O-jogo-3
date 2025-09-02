# BrasilSim MVP - Simulador Estadual Brasileiro

## 🇧🇷 Sobre o Projeto

O BrasilSim MVP é um simulador político completo que permite aos usuários gerenciar um estado brasileiro, tomando decisões políticas e acompanhando a evolução de indicadores socioeconômicos ao longo do tempo.

### ✨ Funcionalidades Principais

- **25 Indicadores Socioeconômicos** organizados por categoria
- **8 Recursos Econômicos** com produção e consumo dinâmico
- **14 Decisões Políticas** que afetam indicadores e ideologia
- **Sistema Ideológico Emergente** com 3 eixos (Econômico, Social, Político)
- **26 Eventos** (12 ideológicos + 14 aleatórios) com narrativa procedural
- **Interface Web Moderna** e responsiva
- **Fatores Regionais** que influenciam produção e eventos

## 🎮 Como Jogar

1. **Crie um Estado**: Escolha nome, região e tipo de governo
2. **Gerencie Recursos**: Acompanhe produção/consumo de 8 recursos econômicos
3. **Tome Decisões**: 3 decisões políticas disponíveis por vez
4. **Avance Ciclos**: Veja a evolução natural dos indicadores
5. **Acompanhe Eventos**: Eventos ideológicos e aleatórios afetam seu estado
6. **Monitore Ideologia**: Classificação política emergente baseada nas decisões

## 🏗️ Arquitetura Técnica

### Backend (Flask)
- **Framework**: Flask com SQLAlchemy
- **Banco de Dados**: SQLite (adequado para pequeno/médio porte)
- **APIs REST**: Endpoints completos para todas as funcionalidades
- **Modelos**: Estados, Decisões, Eventos, Histórico

### Frontend (HTML/CSS/JavaScript)
- **Interface**: HTML5 com CSS3 e JavaScript vanilla
- **Design**: Responsivo com gradientes e animações
- **Comunicação**: Fetch API para consumir backend
- **UX**: Feedback visual e navegação intuitiva

### Estrutura de Dados
```
Estado
├── 25 Indicadores (PIB, Educação, Saúde, etc.)
├── 8 Recursos (Alimentos, Energia, Petróleo, etc.)
├── Ideologia (3 eixos: Econômico, Social, Político)
├── Histórico de Decisões
└── Histórico de Eventos
```

## 📊 Sistema de Indicadores

### Economia (5 indicadores)
- PIB per capita, Desemprego, Inflação, Arrecadação, Dívida Pública

### Educação (5 indicadores)
- Anos de Estudo, Nota ENEM, Evasão Escolar, Analfabetismo, Ensino Superior

### Saúde (5 indicadores)
- Expectativa de Vida, Mortalidade Infantil, Leitos Hospitalares, Médicos, Saneamento

### Segurança (5 indicadores)
- Homicídios, Crimes Patrimoniais, Confiança na Polícia, População Carcerária, Feminicídios

### Governança (3 indicadores)
- Transparência, Corrupção, Participação Eleitoral

### Infraestrutura (2 indicadores)
- Vias Urbanas, Acesso à Internet

## 💰 Sistema de Recursos Econômicos

1. **🌾 Alimentos** - Produção agrícola e pecuária (toneladas/mês)
2. **⚡ Energia** - Energia elétrica e renovável (MW/h)
3. **🛢️ Petróleo** - Petróleo e derivados (barris/mês)
4. **💧 Água** - Água potável tratada (milhões L/mês)
5. **🌳 Madeira** - Madeira e produtos florestais (m³/mês)
6. **🏢 Serviços** - Setor de serviços (índice)
7. **🏭 Indústria** - Produção industrial (índice)
8. **🏖️ Turismo** - Setor turístico (mil visitantes/mês)

### Fatores Regionais
- **Norte**: +Madeira, +Petróleo, +Descobertas
- **Nordeste**: +Turismo, +Secas, +Petróleo
- **Centro-Oeste**: +Alimentos, +Agronegócio
- **Sudeste**: +Indústria, +Serviços, +Inovação
- **Sul**: +Tecnologia, +Educação, +Cooperativismo

## 🗳️ Sistema de Decisões Políticas

### Categorias de Decisões
- **💰 Economia**: Impostos, programas sociais, infraestrutura
- **🏥 Saúde**: Privatização, SUS, campanhas de vacinação
- **📚 Educação**: Vouchers, ensino técnico, universidades
- **🚔 Segurança**: Tolerância zero, prevenção, legalização
- **🌱 Meio Ambiente**: Energia renovável, licenças ambientais

### Efeitos das Decisões
- **Indicadores**: Mudanças graduais nos 25 indicadores
- **Recursos**: Impacto na produção/consumo
- **Ideologia**: Movimento nos 3 eixos ideológicos
- **Cooldown**: 5 ciclos para evitar repetição

## 🏛️ Sistema Ideológico

### 3 Eixos Ideológicos
1. **📊 Econômico**: Comunista ↔ Neoliberal (-100 a +100)
2. **👥 Social**: Progressista ↔ Conservador (-100 a +100)
3. **⚖️ Político**: Libertário ↔ Totalitário (-100 a +100)

### 7 Níveis por Eixo
- **Econômico**: Comunista → Socialista → Social-Democrata → Misto → Liberal → Neoliberal → Ultraliberal
- **Social**: Revolucionário → Progressista → Liberal Social → Moderado → Conservador → Tradicionalista → Reacionário
- **Político**: Anarquista → Libertário → Democrático → Republicano → Autoritário → Totalitário → Ditatorial

### Classificações Compostas
- Social-Democracia Nórdica, Liberalismo Progressista, Conservadorismo Liberal, etc.

## 🎲 Sistema de Eventos

### Eventos Aleatórios (14)
- **🌊 Desastres**: Enchentes, secas, terremotos
- **🔬 Descobertas**: Petróleo, inovação tecnológica, arqueologia
- **📉 Crises**: Financeira, corrupção, greves
- **📈 Booms**: Turístico, investimento estrangeiro
- **⚖️ Neutros**: Mudança demográfica, reforma administrativa

### Eventos Ideológicos (12)
- **Baseados na classificação política atual**
- **Consequências de longo prazo das decisões**
- **Feedback loops** que afetam futuras decisões

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.8+
- pip (gerenciador de pacotes Python)

### Instalação
```bash
# 1. Clone ou extraia o projeto
cd brasilsim-v3

# 2. Crie ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# 3. Instale dependências
pip install -r requirements.txt

# 4. Execute o servidor
cd src
python main.py
```

### Acesso
- **Interface Web**: http://localhost:5002/static/index.html
- **API**: http://localhost:5002/api/

## 📡 APIs Disponíveis

### Estados
- `GET /api/states` - Listar todos os estados
- `POST /api/states` - Criar novo estado
- `GET /api/states/{id}` - Detalhes do estado
- `POST /api/states/{id}/advance` - Avançar ciclo

### Recursos
- `GET /api/states/{id}/resources` - Recursos econômicos

### Decisões
- `GET /api/states/{id}/decisions` - Decisões disponíveis
- `POST /api/states/{id}/decisions/{decision_id}` - Tomar decisão

### Ideologia
- `GET /api/states/{id}/ideology-detailed` - Classificação ideológica

### Eventos
- `GET /api/states/{id}/events` - Eventos ideológicos
- `GET /api/states/{id}/random-events` - Eventos aleatórios
- `GET /api/states/{id}/all-events` - Todos os eventos

## 🔧 Configuração para Produção

### Banco de Dados
- **Desenvolvimento**: SQLite (incluído)
- **Produção**: Recomendado PostgreSQL ou MySQL para alta concorrência

### Servidor Web
- **Desenvolvimento**: Flask dev server
- **Produção**: Gunicorn + Nginx recomendado

### Variáveis de Ambiente
```bash
FLASK_ENV=production
DATABASE_URL=sqlite:///brasilsim.db  # ou PostgreSQL/MySQL
SECRET_KEY=sua_chave_secreta_aqui
```

## 📁 Estrutura do Projeto

```
brasilsim-v3/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── state_advanced.py      # Modelo principal do estado
│   │   ├── political_decision.py  # Decisões políticas
│   │   ├── ideology_event.py      # Eventos ideológicos
│   │   └── random_event.py        # Eventos aleatórios
│   ├── data/
│   │   ├── indicators_config.json # Configuração dos indicadores
│   │   ├── initial_decisions.py   # Decisões iniciais
│   │   ├── initial_ideology_events.py
│   │   └── initial_random_events.py
│   ├── static/
│   │   ├── index.html            # Interface principal
│   │   └── js/
│   │       └── mvp.js           # JavaScript da interface
│   └── main.py                  # Servidor Flask principal
├── requirements.txt             # Dependências Python
└── README.md                   # Este arquivo
```

## 🎯 Roadmap Futuro

### Fase 2 - Economia Avançada
- Sistema de mercado entre estados
- Orçamento estadual detalhado
- Comércio internacional

### Fase 3 - Social e Diplomacia
- Relações entre estados
- Sistema de alianças
- Migração populacional

### Fase 4 - Polimento
- Gráficos avançados
- Sistema de conquistas
- Modo multiplayer

## 🤝 Contribuição

Este é um projeto educativo que demonstra conceitos de:
- Simulação política
- Sistemas emergentes
- Desenvolvimento web full-stack
- Modelagem de dados complexos

## 📄 Licença

Projeto educativo - uso livre para fins acadêmicos e de aprendizado.

## 🎮 Demo Online

**URL**: https://8xhpiqcqknm0.manus.space/static/index.html

---

**Desenvolvido com ❤️ para educação política e simulação de sistemas complexos** 🇧🇷

