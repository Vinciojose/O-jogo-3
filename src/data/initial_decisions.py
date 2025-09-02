"""
Decisões políticas iniciais para popular o banco de dados
"""

INITIAL_DECISIONS = [
    # ECONOMIA
    {
        'title': 'Reduzir Impostos sobre Empresas',
        'description': 'Diminuir a carga tributária sobre o setor empresarial para estimular investimentos e geração de empregos.',
        'category': 'economia',
        'indicator_effects': {
            'pib_per_capita': 1500,
            'desemprego': -2.0,
            'arrecadacao': -2000
        },
        'resource_effects': {
            'industria_producao': 5.0,
            'servicos_producao': 3.0
        },
        'economic_score': 8.0,  # Mais neoliberal
        'social_score': 0.0,
        'political_score': -2.0  # Menos intervenção estatal
    },
    {
        'title': 'Aumentar Programas Sociais',
        'description': 'Expandir programas de transferência de renda e assistência social para reduzir a desigualdade.',
        'category': 'economia',
        'indicator_effects': {
            'desemprego': -1.0,
            'arrecadacao': -3000,
            'expectativa_vida': 0.5
        },
        'resource_effects': {
            'alimentos_consumo': 2000
        },
        'economic_score': -6.0,  # Mais socialista
        'social_score': -4.0,    # Mais progressista
        'political_score': 3.0   # Mais intervenção estatal
    },
    {
        'title': 'Investir em Infraestrutura',
        'description': 'Grandes investimentos em estradas, pontes, energia e telecomunicações para modernizar o estado.',
        'category': 'infraestrutura',
        'indicator_effects': {
            'vias_urbanas_boas': 8.0,
            'energia_eletrica': 3.0,
            'internet_banda_larga': 5.0,
            'arrecadacao': -5000
        },
        'resource_effects': {
            'energia_producao': 200,
            'industria_producao': 3.0
        },
        'economic_score': 2.0,
        'social_score': 0.0,
        'political_score': 4.0  # Mais intervenção estatal
    },
    
    # SAÚDE
    {
        'title': 'Privatizar Hospitais Públicos',
        'description': 'Transferir a gestão de hospitais públicos para a iniciativa privada para melhorar a eficiência.',
        'category': 'saude',
        'indicator_effects': {
            'fila_atendimento': -5,
            'cobertura_sus': -10.0,
            'arrecadacao': 2000
        },
        'economic_score': 7.0,   # Mais neoliberal
        'social_score': 5.0,     # Mais conservador
        'political_score': -3.0  # Menos estado
    },
    {
        'title': 'Expandir o SUS',
        'description': 'Aumentar investimentos no Sistema Único de Saúde, construindo novos postos e contratando profissionais.',
        'category': 'saude',
        'indicator_effects': {
            'cobertura_sus': 8.0,
            'fila_atendimento': -8,
            'expectativa_vida': 1.0,
            'arrecadacao': -4000
        },
        'economic_score': -5.0,  # Mais socialista
        'social_score': -3.0,    # Mais progressista
        'political_score': 5.0   # Mais estado
    },
    {
        'title': 'Campanha de Vacinação',
        'description': 'Implementar campanha massiva de vacinação e prevenção de doenças.',
        'category': 'saude',
        'indicator_effects': {
            'expectativa_vida': 0.8,
            'mortalidade_infantil': -2.0,
            'arrecadacao': -1000
        },
        'economic_score': 0.0,
        'social_score': -2.0,    # Mais progressista
        'political_score': 2.0
    },
    
    # EDUCAÇÃO
    {
        'title': 'Vouchers Educacionais',
        'description': 'Criar sistema de vouchers para que famílias escolham escolas privadas com subsídio público.',
        'category': 'educacao',
        'indicator_effects': {
            'alfabetizacao': 3.0,
            'anos_estudo': 0.5,
            'evasao_escolar': -2.0,
            'arrecadacao': -2000
        },
        'economic_score': 6.0,   # Mais neoliberal
        'social_score': 3.0,     # Mais conservador
        'political_score': -2.0
    },
    {
        'title': 'Ensino Técnico Gratuito',
        'description': 'Expandir a rede de ensino técnico e profissionalizante gratuito.',
        'category': 'educacao',
        'indicator_effects': {
            'anos_estudo': 1.0,
            'evasao_escolar': -3.0,
            'desemprego': -1.5,
            'arrecadacao': -3000
        },
        'resource_effects': {
            'servicos_producao': 4.0,
            'industria_producao': 2.0
        },
        'economic_score': -2.0,
        'social_score': -1.0,
        'political_score': 3.0
    },
    {
        'title': 'Universidades Públicas',
        'description': 'Investir massivamente em universidades públicas e pesquisa científica.',
        'category': 'educacao',
        'indicator_effects': {
            'anos_estudo': 1.5,
            'nota_enem': 30,
            'arrecadacao': -4000
        },
        'resource_effects': {
            'servicos_producao': 6.0
        },
        'economic_score': -4.0,  # Mais socialista
        'social_score': -3.0,    # Mais progressista
        'political_score': 4.0
    },
    
    # SEGURANÇA
    {
        'title': 'Tolerância Zero',
        'description': 'Implementar política de tolerância zero contra crimes, aumentando policiamento e punições.',
        'category': 'seguranca',
        'indicator_effects': {
            'homicidios': -3.0,
            'crimes_patrimoniais': -200,
            'efetivo_policial': 50,
            'arrecadacao': -2000
        },
        'economic_score': 2.0,
        'social_score': 8.0,     # Mais conservador
        'political_score': 6.0   # Mais autoritário
    },
    {
        'title': 'Políticas de Prevenção',
        'description': 'Focar em prevenção da violência através de programas sociais e educação.',
        'category': 'seguranca',
        'indicator_effects': {
            'homicidios': -2.0,
            'confianca_policia': 5.0,
            'anos_estudo': 0.3,
            'arrecadacao': -2500
        },
        'economic_score': -3.0,
        'social_score': -5.0,    # Mais progressista
        'political_score': 1.0
    },
    {
        'title': 'Legalizar Cannabis',
        'description': 'Legalizar e regular o uso medicinal e recreativo da cannabis.',
        'category': 'seguranca',
        'indicator_effects': {
            'crimes_patrimoniais': -150,
            'arrecadacao': 1500,
            'confianca_policia': -2.0
        },
        'economic_score': 3.0,   # Mais liberal
        'social_score': -8.0,    # Muito progressista
        'political_score': -4.0  # Menos autoritário
    },
    
    # MEIO AMBIENTE
    {
        'title': 'Energia Renovável',
        'description': 'Investir massivamente em energia solar, eólica e outras fontes renováveis.',
        'category': 'ambiente',
        'indicator_effects': {
            'energia_eletrica': 5.0,
            'arrecadacao': -3000
        },
        'resource_effects': {
            'energia_producao': 300
        },
        'economic_score': 1.0,
        'social_score': -4.0,    # Mais progressista
        'political_score': 2.0
    },
    {
        'title': 'Flexibilizar Licenças Ambientais',
        'description': 'Simplificar processos de licenciamento ambiental para atrair investimentos.',
        'category': 'ambiente',
        'indicator_effects': {
            'pib_per_capita': 2000,
            'desemprego': -1.0
        },
        'resource_effects': {
            'industria_producao': 4.0,
            'madeira_producao': 1000
        },
        'economic_score': 7.0,   # Mais neoliberal
        'social_score': 4.0,     # Mais conservador
        'political_score': -1.0
    }
]

