"""
Eventos aleatórios iniciais que podem afetar qualquer estado
"""

INITIAL_RANDOM_EVENTS = [
    # DESASTRES NATURAIS
    {
        'title': 'Enchente Severa',
        'description': 'Chuvas torrenciais causam enchentes generalizadas, danificando infraestrutura e afetando a economia local.',
        'event_type': 'disaster',
        'category': 'natural',
        'indicator_effects': {
            'pib_per_capita': -1500,
            'vias_urbanas_boas': -8.0,
            'agua_tratada': -5.0,
            'homicidios': 1.0
        },
        'resource_effects': {
            'alimentos_producao': -2000,
            'agua_producao': -500000,
            'turismo_producao': -5.0
        },
        'probability': 0.08,
        'duration_cycles': 2,
        'cooldown_cycles': 15,
        'regional_modifier': '{"Norte": 1.5, "Nordeste": 0.8, "Sul": 1.2, "Sudeste": 1.0, "Centro-Oeste": 0.9}'
    },
    {
        'title': 'Seca Prolongada',
        'description': 'Período de estiagem afeta agricultura, abastecimento de água e geração de energia.',
        'event_type': 'disaster',
        'category': 'natural',
        'indicator_effects': {
            'pib_per_capita': -2000,
            'agua_tratada': -10.0,
            'energia_renovavel': -6.0
        },
        'resource_effects': {
            'alimentos_producao': -5000,
            'agua_producao': -1000000,
            'energia_producao': -800
        },
        'probability': 0.06,
        'duration_cycles': 3,
        'cooldown_cycles': 20,
        'regional_modifier': '{"Nordeste": 2.0, "Centro-Oeste": 1.3, "Norte": 0.7, "Sul": 0.8, "Sudeste": 1.0}'
    },
    {
        'title': 'Terremoto',
        'description': 'Abalo sísmico causa danos à infraestrutura e gera pânico na população.',
        'event_type': 'disaster',
        'category': 'natural',
        'indicator_effects': {
            'vias_urbanas_boas': -12.0,
            'internet_banda_larga': -8.0,
            'homicidios': 0.5,
            'confianca_policia': -2.0
        },
        'resource_effects': {
            'industria_producao': -8.0,
            'turismo_producao': -10.0
        },
        'probability': 0.03,
        'duration_cycles': 1,
        'cooldown_cycles': 30,
        'regional_modifier': '{"Nordeste": 1.5, "Norte": 1.2, "Centro-Oeste": 0.8, "Sul": 0.7, "Sudeste": 1.0}'
    },
    
    # DESCOBERTAS E INOVAÇÕES
    {
        'title': 'Descoberta de Petróleo',
        'description': 'Nova jazida de petróleo é descoberta, impulsionando a economia e atraindo investimentos.',
        'event_type': 'discovery',
        'category': 'economic',
        'indicator_effects': {
            'pib_per_capita': 4000,
            'desemprego': -3.0,
            'arrecadacao': 5000
        },
        'resource_effects': {
            'petroleo_producao': 15000,
            'industria_producao': 10.0
        },
        'probability': 0.04,
        'duration_cycles': 1,
        'cooldown_cycles': 50,
        'regional_modifier': '{"Norte": 1.8, "Nordeste": 1.5, "Sudeste": 1.2, "Sul": 0.8, "Centro-Oeste": 1.0}'
    },
    {
        'title': 'Inovação Tecnológica',
        'description': 'Startup local desenvolve tecnologia revolucionária, atraindo investidores e talentos.',
        'event_type': 'discovery',
        'category': 'technological',
        'indicator_effects': {
            'pib_per_capita': 2500,
            'anos_estudo': 0.5,
            'internet_banda_larga': 6.0,
            'nota_enem': 15
        },
        'resource_effects': {
            'servicos_producao': 8.0
        },
        'probability': 0.07,
        'duration_cycles': 1,
        'cooldown_cycles': 25,
        'regional_modifier': '{"Sudeste": 1.5, "Sul": 1.3, "Centro-Oeste": 1.0, "Nordeste": 0.8, "Norte": 0.7}'
    },
    {
        'title': 'Descoberta Arqueológica',
        'description': 'Sítio arqueológico importante é descoberto, impulsionando turismo cultural.',
        'event_type': 'discovery',
        'category': 'social',
        'indicator_effects': {
            'anos_estudo': 0.3,
            'nota_enem': 10
        },
        'resource_effects': {
            'turismo_producao': 12.0,
            'servicos_producao': 3.0
        },
        'probability': 0.05,
        'duration_cycles': 1,
        'cooldown_cycles': 40,
        'regional_modifier': '{"Nordeste": 1.4, "Norte": 1.3, "Centro-Oeste": 1.2, "Sudeste": 1.0, "Sul": 0.9}'
    },
    
    # CRISES ECONÔMICAS
    {
        'title': 'Crise Financeira Global',
        'description': 'Instabilidade nos mercados internacionais afeta investimentos e exportações.',
        'event_type': 'crisis',
        'category': 'economic',
        'indicator_effects': {
            'pib_per_capita': -3000,
            'desemprego': 4.0,
            'inflacao': 2.5,
            'arrecadacao': -4000
        },
        'resource_effects': {
            'industria_producao': -6.0,
            'servicos_producao': -4.0
        },
        'probability': 0.06,
        'duration_cycles': 4,
        'cooldown_cycles': 30,
        'min_cycle': 10
    },
    {
        'title': 'Escândalo de Corrupção',
        'description': 'Grande esquema de corrupção é descoberto, abalando a confiança nas instituições.',
        'event_type': 'crisis',
        'category': 'political',
        'indicator_effects': {
            'corrupcao': -8.0,
            'confianca_policia': -4.0,
            'qualidade_gestao': -1.0,
            'arrecadacao': -2000
        },
        'probability': 0.08,
        'duration_cycles': 3,
        'cooldown_cycles': 20,
        'min_cycle': 5
    },
    {
        'title': 'Greve Geral',
        'description': 'Movimento grevista paralisa serviços públicos e afeta a economia.',
        'event_type': 'crisis',
        'category': 'social',
        'indicator_effects': {
            'pib_per_capita': -1000,
            'qualidade_gestao': -0.5,
            'vias_urbanas_boas': -3.0
        },
        'resource_effects': {
            'servicos_producao': -5.0,
            'industria_producao': -3.0
        },
        'probability': 0.07,
        'duration_cycles': 2,
        'cooldown_cycles': 15,
        'required_indicators': '{"desemprego": ">15"}'
    },
    
    # EVENTOS POSITIVOS
    {
        'title': 'Boom Turístico',
        'description': 'Campanha de marketing bem-sucedida atrai turistas de todo o país e exterior.',
        'event_type': 'boom',
        'category': 'economic',
        'indicator_effects': {
            'pib_per_capita': 2000,
            'desemprego': -2.0,
            'arrecadacao': 3000
        },
        'resource_effects': {
            'turismo_producao': 15.0,
            'servicos_producao': 6.0
        },
        'probability': 0.09,
        'duration_cycles': 2,
        'cooldown_cycles': 18,
        'required_indicators': '{"homicidios": "<8"}'
    },
    {
        'title': 'Investimento Estrangeiro',
        'description': 'Multinacional decide instalar grande fábrica no estado, gerando empregos.',
        'event_type': 'boom',
        'category': 'economic',
        'indicator_effects': {
            'pib_per_capita': 3500,
            'desemprego': -4.0,
            'arrecadacao': 2500
        },
        'resource_effects': {
            'industria_producao': 12.0,
            'servicos_producao': 4.0
        },
        'probability': 0.06,
        'duration_cycles': 1,
        'cooldown_cycles': 25,
        'required_indicators': '{"qualidade_gestao": ">6", "corrupcao": ">60"}'
    },
    {
        'title': 'Festival Cultural',
        'description': 'Grande festival cultural coloca o estado no mapa, atraindo atenção nacional.',
        'event_type': 'boom',
        'category': 'social',
        'indicator_effects': {
            'anos_estudo': 0.4,
            'nota_enem': 12
        },
        'resource_effects': {
            'turismo_producao': 8.0,
            'servicos_producao': 5.0
        },
        'probability': 0.10,
        'duration_cycles': 1,
        'cooldown_cycles': 12
    },
    
    # EVENTOS NEUTROS/ESPECIAIS
    {
        'title': 'Mudança Demográfica',
        'description': 'Migração interna altera perfil populacional, trazendo novos desafios e oportunidades.',
        'event_type': 'neutral',
        'category': 'social',
        'indicator_effects': {
            'desemprego': 1.5,
            'anos_estudo': 0.3,
            'homicidios': 0.8,
            'crimes_patrimoniais': 50
        },
        'resource_effects': {
            'servicos_producao': 3.0,
            'alimentos_consumo': 1000
        },
        'probability': 0.08,
        'duration_cycles': 1,
        'cooldown_cycles': 20,
        'min_cycle': 8
    },
    {
        'title': 'Reforma Administrativa',
        'description': 'Modernização da máquina pública melhora eficiência mas gera resistências.',
        'event_type': 'neutral',
        'category': 'political',
        'indicator_effects': {
            'qualidade_gestao': 1.2,
            'arrecadacao': 1500,
            'corrupcao': 3.0,
            'desemprego': 0.8
        },
        'probability': 0.07,
        'duration_cycles': 2,
        'cooldown_cycles': 30,
        'min_cycle': 12
    }
]

