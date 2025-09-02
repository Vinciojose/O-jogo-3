"""
Eventos ideológicos iniciais baseados na classificação política do estado
"""

INITIAL_IDEOLOGY_EVENTS = [
    # EVENTOS ECONÔMICOS
    {
        'title': 'Boom Econômico Liberal',
        'description': 'Políticas de livre mercado atraem investimentos estrangeiros massivos, gerando crescimento acelerado.',
        'event_type': 'positive',
        'economic_min': 25.0,  # Liberal ou mais
        'economic_max': 100.0,
        'indicator_effects': {
            'pib_per_capita': 3000,
            'desemprego': -3.0,
            'inflacao': 1.5
        },
        'resource_effects': {
            'industria_producao': 8.0,
            'servicos_producao': 6.0
        },
        'probability': 0.15,
        'min_cycle': 5
    },
    {
        'title': 'Crise de Confiança no Mercado',
        'description': 'Excesso de desregulamentação gera instabilidade financeira e fuga de capitais.',
        'event_type': 'negative',
        'economic_min': 40.0,  # Neoliberal extremo
        'economic_max': 100.0,
        'indicator_effects': {
            'pib_per_capita': -2500,
            'desemprego': 4.0,
            'inflacao': -2.0
        },
        'resource_effects': {
            'industria_producao': -5.0
        },
        'probability': 0.12,
        'min_cycle': 8
    },
    {
        'title': 'Programa de Pleno Emprego',
        'description': 'Políticas socialistas de investimento público criam milhares de empregos diretos.',
        'event_type': 'positive',
        'economic_min': -100.0,
        'economic_max': -25.0,  # Socialista ou mais à esquerda
        'indicator_effects': {
            'desemprego': -4.0,
            'arrecadacao': -3000,
            'expectativa_vida': 0.8
        },
        'resource_effects': {
            'servicos_producao': 5.0
        },
        'probability': 0.18,
        'min_cycle': 3
    },
    
    # EVENTOS SOCIAIS
    {
        'title': 'Revolução Cultural Progressista',
        'description': 'Movimentos sociais progressistas transformam a cultura local, atraindo jovens talentos.',
        'event_type': 'positive',
        'social_min': -100.0,
        'social_max': -30.0,  # Progressista
        'indicator_effects': {
            'alfabetizacao': 4.0,
            'anos_estudo': 0.8,
            'nota_enem': 25
        },
        'resource_effects': {
            'turismo_producao': 15.0,
            'servicos_producao': 4.0
        },
        'probability': 0.14,
        'min_cycle': 6
    },
    {
        'title': 'Conflitos Culturais',
        'description': 'Tensões entre valores progressistas e tradicionais geram instabilidade social.',
        'event_type': 'negative',
        'social_min': -20.0,  # Moderado tendendo progressista
        'social_max': 20.0,   # Moderado tendendo conservador
        'indicator_effects': {
            'homicidios': 2.0,
            'crimes_patrimoniais': 100,
            'confianca_policia': -3.0
        },
        'probability': 0.10,
        'min_cycle': 4
    },
    {
        'title': 'Renascimento Tradicional',
        'description': 'Valores tradicionais fortalecem coesão social e reduzem criminalidade.',
        'event_type': 'positive',
        'social_min': 30.0,  # Conservador
        'social_max': 100.0,
        'indicator_effects': {
            'homicidios': -2.5,
            'crimes_patrimoniais': -150,
            'confianca_policia': 4.0
        },
        'probability': 0.16,
        'min_cycle': 5
    },
    
    # EVENTOS POLÍTICOS
    {
        'title': 'Transparência Democrática',
        'description': 'Instituições democráticas fortes aumentam a confiança pública e reduzem corrupção.',
        'event_type': 'positive',
        'political_min': -100.0,
        'political_max': -15.0,  # Democrático
        'indicator_effects': {
            'corrupcao': 8.0,
            'qualidade_gestao': 1.2,
            'arrecadacao': 1500
        },
        'probability': 0.20,
        'min_cycle': 7
    },
    {
        'title': 'Eficiência Autoritária',
        'description': 'Concentração de poder acelera implementação de políticas, mas gera tensões.',
        'event_type': 'neutral',
        'political_min': 25.0,  # Autoritário
        'political_max': 100.0,
        'indicator_effects': {
            'qualidade_gestao': 1.5,
            'vias_urbanas_boas': 6.0,
            'confianca_policia': -2.0
        },
        'resource_effects': {
            'industria_producao': 3.0
        },
        'probability': 0.17,
        'min_cycle': 4
    },
    {
        'title': 'Repressão Política',
        'description': 'Autoritarismo extremo gera resistência popular e instabilidade.',
        'event_type': 'negative',
        'political_min': 45.0,  # Totalitário
        'political_max': 100.0,
        'indicator_effects': {
            'homicidios': 3.0,
            'evasao_escolar': 2.0,
            'confianca_policia': -5.0
        },
        'resource_effects': {
            'turismo_producao': -10.0
        },
        'probability': 0.13,
        'min_cycle': 8
    },
    
    # EVENTOS COMBINADOS
    {
        'title': 'Milagre Social-Democrata',
        'description': 'Combinação de economia mista e valores progressistas cria sociedade próspera.',
        'event_type': 'positive',
        'economic_min': -25.0,
        'economic_max': 10.0,   # Social-democrata a misto
        'social_min': -40.0,
        'social_max': -10.0,    # Progressista
        'political_min': -25.0,
        'political_max': 15.0,  # Democrático a republicano
        'indicator_effects': {
            'pib_per_capita': 2000,
            'desemprego': -2.5,
            'expectativa_vida': 1.2,
            'alfabetizacao': 3.0
        },
        'probability': 0.08,
        'min_cycle': 10
    },
    {
        'title': 'Colapso Extremista',
        'description': 'Ideologias extremas em múltiplos eixos geram instabilidade generalizada.',
        'event_type': 'negative',
        'indicator_effects': {
            'pib_per_capita': -1500,
            'homicidios': 2.0,
            'evasao_escolar': 3.0,
            'corrupcao': -5.0
        },
        'resource_effects': {
            'turismo_producao': -8.0
        },
        'probability': 0.05,
        'min_cycle': 12,
        'required_indicators': '{"economic_ideology": ">40", "social_ideology": ">40", "political_ideology": ">40"}'
    },
    
    # EVENTOS ESPECIAIS
    {
        'title': 'Inovação Libertária',
        'description': 'Liberdade econômica e social extrema atrai startups e inovadores.',
        'event_type': 'positive',
        'economic_min': 35.0,   # Neoliberal
        'economic_max': 100.0,
        'social_min': -100.0,
        'social_max': -20.0,    # Progressista
        'political_min': -100.0,
        'political_max': -20.0, # Libertário
        'indicator_effects': {
            'pib_per_capita': 2500,
            'internet_banda_larga': 8.0,
            'anos_estudo': 0.6
        },
        'resource_effects': {
            'servicos_producao': 7.0
        },
        'probability': 0.06,
        'min_cycle': 15
    }
]

