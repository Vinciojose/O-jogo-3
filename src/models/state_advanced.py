from datetime import datetime
import json
import os
from . import db

class StateAdvanced(db.Model):
    """
    Modelo Avançado de Estado - com 25 indicadores socioeconômicos realistas
    """
    __tablename__ = 'states_advanced'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    region = db.Column(db.String(50), nullable=False)
    government_type = db.Column(db.String(50), nullable=False)
    
    # Relacionamento com usuário (removido para simplificar)
    # user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    
    # ECONOMIA (4 indicadores)
    pib_per_capita = db.Column(db.Float, default=35000.0)
    desemprego = db.Column(db.Float, default=12.0)
    inflacao = db.Column(db.Float, default=4.5)
    arrecadacao = db.Column(db.Float, default=18000.0)
    
    # EDUCAÇÃO (4 indicadores)
    alfabetizacao = db.Column(db.Float, default=88.0)
    anos_estudo = db.Column(db.Float, default=8.5)
    evasao_escolar = db.Column(db.Float, default=12.0)
    nota_enem = db.Column(db.Integer, default=520)
    
    # SAÚDE (4 indicadores)
    expectativa_vida = db.Column(db.Float, default=75.0)
    mortalidade_infantil = db.Column(db.Float, default=15.0)
    cobertura_sus = db.Column(db.Float, default=85.0)
    fila_atendimento = db.Column(db.Integer, default=30)
    
    # SEGURANÇA (4 indicadores)
    homicidios = db.Column(db.Float, default=25.0)
    crimes_patrimoniais = db.Column(db.Integer, default=1200)
    efetivo_policial = db.Column(db.Integer, default=300)
    confianca_policia = db.Column(db.Float, default=45.0)
    
    # GOVERNANÇA (2 indicadores)
    corrupcao = db.Column(db.Integer, default=50)  # 0=corrupto, 100=íntegro
    qualidade_gestao = db.Column(db.Float, default=5.5)
    
    # INFRAESTRUTURA (7 indicadores)
    agua_potavel = db.Column(db.Float, default=85.0)
    esgoto_tratado = db.Column(db.Float, default=65.0)
    energia_eletrica = db.Column(db.Float, default=95.0)
    vias_urbanas_boas = db.Column(db.Float, default=55.0)
    internet_banda_larga = db.Column(db.Float, default=70.0)
    transporte_publico = db.Column(db.Float, default=60.0)
    urbanizacao = db.Column(db.Float, default=75.0)
    
    # RECURSOS ECONÔMICOS (8 recursos) - Produção e Consumo
    # Alimentos (toneladas/mês)
    alimentos_producao = db.Column(db.Float, default=50000.0)
    alimentos_consumo = db.Column(db.Float, default=45000.0)
    alimentos_estoque = db.Column(db.Float, default=10000.0)
    
    # Energia (MW/h)
    energia_producao = db.Column(db.Float, default=2500.0)
    energia_consumo = db.Column(db.Float, default=2200.0)
    energia_estoque = db.Column(db.Float, default=500.0)
    
    # Petróleo (barris/mês)
    petroleo_producao = db.Column(db.Float, default=15000.0)
    petroleo_consumo = db.Column(db.Float, default=18000.0)
    petroleo_estoque = db.Column(db.Float, default=5000.0)
    
    # Água (milhões de litros/mês)
    agua_producao = db.Column(db.Float, default=800.0)
    agua_consumo = db.Column(db.Float, default=750.0)
    agua_estoque = db.Column(db.Float, default=100.0)
    
    # Madeira (m³/mês)
    madeira_producao = db.Column(db.Float, default=8000.0)
    madeira_consumo = db.Column(db.Float, default=6000.0)
    madeira_estoque = db.Column(db.Float, default=2000.0)
    
    # Serviços (índice de capacidade)
    servicos_producao = db.Column(db.Float, default=75.0)
    servicos_consumo = db.Column(db.Float, default=70.0)
    servicos_estoque = db.Column(db.Float, default=10.0)
    
    # Indústria (índice de produção)
    industria_producao = db.Column(db.Float, default=65.0)
    industria_consumo = db.Column(db.Float, default=60.0)
    industria_estoque = db.Column(db.Float, default=15.0)
    
    # Turismo (visitantes/mês em milhares)
    turismo_producao = db.Column(db.Float, default=120.0)
    turismo_consumo = db.Column(db.Float, default=100.0)
    turismo_estoque = db.Column(db.Float, default=20.0)
    
    # SISTEMA IDEOLÓGICO (pontuações ocultas)
    # Eixo Econômico: -100 (Comunismo) a +100 (Neoliberalismo)
    economic_ideology = db.Column(db.Float, default=0.0)
    
    # Eixo Social: -100 (Progressismo) a +100 (Conservadorismo)  
    social_ideology = db.Column(db.Float, default=0.0)
    
    # Eixo Político: -100 (Anarquia) a +100 (Totalitarismo)
    political_ideology = db.Column(db.Float, default=0.0)
    
    # METADADOS DE SIMULAÇÃO
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_cycle = db.Column(db.DateTime, default=datetime.utcnow)
    cycle_count = db.Column(db.Integer, default=0)
    simulation_active = db.Column(db.Boolean, default=True)
    cycle_interval = db.Column(db.Integer, default=3600)  # segundos
    
    # HISTÓRICO (JSON)
    indicators_history = db.Column(db.Text, default='[]')
    news_history = db.Column(db.Text, default='[]')
    
    def __init__(self, name, region, government_type, user_id=None):
        self.name = name
        self.region = region
        self.government_type = government_type
        self.user_id = user_id
        self.metadata = {}  # Para armazenar dados de tempo real
        self._load_initial_values()
    
    def get_metadata(self, key: str, default=None):
        """Recupera valor dos metadados"""
        return self.metadata.get(key, default)
    
    def set_metadata(self, key: str, value):
        """Define valor nos metadados"""
        self.metadata[key] = value
    
    def _load_initial_values(self):
        """Carrega valores iniciais dos indicadores baseado na configuração"""
        try:
            config_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'indicators_config.json')
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            # Aplica valores iniciais de cada categoria
            for category, indicators in config.items():
                for indicator_name, indicator_config in indicators.items():
                    if hasattr(self, indicator_name):
                        setattr(self, indicator_name, indicator_config['initial_value'])
        except Exception as e:
            print(f"Erro ao carregar configuração inicial: {e}")
    
    def get_all_indicators(self):
        """Retorna todos os indicadores organizados por categoria"""
        try:
            config_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'indicators_config.json')
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            result = {}
            for category, indicators in config.items():
                result[category] = {}
                for indicator_name, indicator_config in indicators.items():
                    if hasattr(self, indicator_name):
                        current_value = getattr(self, indicator_name)
                        result[category][indicator_name] = {
                            'value': current_value,
                            'config': indicator_config
                        }
            
            return result
        except Exception as e:
            print(f"Erro ao obter indicadores: {e}")
            return {}
    
    def get_all_resources(self):
        """Retorna todos os recursos econômicos organizados"""
        resources = {
            'alimentos': {
                'name': 'Alimentos',
                'unit': 'toneladas/mês',
                'producao': self.alimentos_producao,
                'consumo': self.alimentos_consumo,
                'estoque': self.alimentos_estoque,
                'saldo': self.alimentos_producao - self.alimentos_consumo,
                'description': 'Produção agrícola e pecuária'
            },
            'energia': {
                'name': 'Energia',
                'unit': 'MW/h',
                'producao': self.energia_producao,
                'consumo': self.energia_consumo,
                'estoque': self.energia_estoque,
                'saldo': self.energia_producao - self.energia_consumo,
                'description': 'Energia elétrica e renovável'
            },
            'petroleo': {
                'name': 'Petróleo',
                'unit': 'barris/mês',
                'producao': self.petroleo_producao,
                'consumo': self.petroleo_consumo,
                'estoque': self.petroleo_estoque,
                'saldo': self.petroleo_producao - self.petroleo_consumo,
                'description': 'Petróleo e derivados'
            },
            'agua': {
                'name': 'Água',
                'unit': 'milhões L/mês',
                'producao': self.agua_producao,
                'consumo': self.agua_consumo,
                'estoque': self.agua_estoque,
                'saldo': self.agua_producao - self.agua_consumo,
                'description': 'Água potável tratada'
            },
            'madeira': {
                'name': 'Madeira',
                'unit': 'm³/mês',
                'producao': self.madeira_producao,
                'consumo': self.madeira_consumo,
                'estoque': self.madeira_estoque,
                'saldo': self.madeira_producao - self.madeira_consumo,
                'description': 'Madeira e produtos florestais'
            },
            'servicos': {
                'name': 'Serviços',
                'unit': 'índice',
                'producao': self.servicos_producao,
                'consumo': self.servicos_consumo,
                'estoque': self.servicos_estoque,
                'saldo': self.servicos_producao - self.servicos_consumo,
                'description': 'Setor de serviços'
            },
            'industria': {
                'name': 'Indústria',
                'unit': 'índice',
                'producao': self.industria_producao,
                'consumo': self.industria_consumo,
                'estoque': self.industria_estoque,
                'saldo': self.industria_producao - self.industria_consumo,
                'description': 'Produção industrial'
            },
            'turismo': {
                'name': 'Turismo',
                'unit': 'mil visitantes/mês',
                'producao': self.turismo_producao,
                'consumo': self.turismo_consumo,
                'estoque': self.turismo_estoque,
                'saldo': self.turismo_producao - self.turismo_consumo,
                'description': 'Setor turístico'
            }
        }
        return resources
    
    def calculate_resource_production(self):
        """Calcula produção de recursos baseada nos indicadores"""
        # Base populacional (assumindo 1 milhão de habitantes como base)
        base_population = 1000000
        
        # Alimentos - baseado em PIB per capita e infraestrutura
        pib_factor = self.pib_per_capita / 35000.0  # Normalizado
        infra_factor = (self.agua_potavel + self.energia_eletrica) / 200.0
        self.alimentos_producao = 50000 * pib_factor * infra_factor
        
        # Energia - baseado em infraestrutura elétrica e PIB
        energia_factor = self.energia_eletrica / 100.0
        self.energia_producao = 2500 * energia_factor * pib_factor
        
        # Petróleo - baseado na região e PIB
        region_oil_factor = {
            'Norte': 1.5, 'Nordeste': 2.0, 'Centro-Oeste': 0.8,
            'Sudeste': 1.2, 'Sul': 0.6
        }.get(self.region, 1.0)
        self.petroleo_producao = 15000 * region_oil_factor * pib_factor
        
        # Água - baseado em infraestrutura de água
        agua_factor = self.agua_potavel / 100.0
        self.agua_producao = 800 * agua_factor
        
        # Madeira - baseado na região
        region_wood_factor = {
            'Norte': 2.5, 'Nordeste': 0.8, 'Centro-Oeste': 1.8,
            'Sudeste': 1.0, 'Sul': 1.5
        }.get(self.region, 1.0)
        self.madeira_producao = 8000 * region_wood_factor
        
        # Serviços - baseado em educação e PIB
        edu_factor = (self.alfabetizacao + self.anos_estudo * 10) / 200.0
        self.servicos_producao = 75 * edu_factor * pib_factor
        
        # Indústria - baseado em PIB e infraestrutura
        self.industria_producao = 65 * pib_factor * infra_factor
        
        # Turismo - baseado em segurança e infraestrutura
        security_factor = (100 - self.homicidios) / 100.0
        transport_factor = self.transporte_publico / 100.0
        self.turismo_producao = 120 * security_factor * transport_factor
    
    def calculate_resource_consumption(self):
        """Calcula consumo de recursos baseado na população e desenvolvimento"""
        # Base populacional e desenvolvimento
        dev_factor = self.calculate_overall_score() / 100.0
        
        # Consumo cresce com desenvolvimento
        self.alimentos_consumo = 45000 * (1 + dev_factor * 0.3)
        self.energia_consumo = 2200 * (1 + dev_factor * 0.5)
        self.petroleo_consumo = 18000 * (1 + dev_factor * 0.4)
        self.agua_consumo = 750 * (1 + dev_factor * 0.2)
        self.madeira_consumo = 6000 * (1 + dev_factor * 0.3)
        self.servicos_consumo = 70 * (1 + dev_factor * 0.4)
        self.industria_consumo = 60 * (1 + dev_factor * 0.3)
        self.turismo_consumo = 100 * (1 + dev_factor * 0.2)
    
    def update_resource_stocks(self):
        """Atualiza estoques baseado na produção e consumo"""
        resources = ['alimentos', 'energia', 'petroleo', 'agua', 'madeira', 'servicos', 'industria', 'turismo']
        
        for resource in resources:
            producao = getattr(self, f'{resource}_producao')
            consumo = getattr(self, f'{resource}_consumo')
            estoque_atual = getattr(self, f'{resource}_estoque')
            
            # Saldo mensal
            saldo = producao - consumo
            novo_estoque = max(0, estoque_atual + saldo)
            
            setattr(self, f'{resource}_estoque', novo_estoque)
    
    def apply_political_decision(self, decision):
        """Aplica uma decisão política ao estado"""
        from .political_decision import StateDecisionHistory
        
        # Aplica efeitos nos indicadores
        indicator_effects = decision.get_indicator_effects()
        applied_effects = {}
        
        for indicator, effect in indicator_effects.items():
            if hasattr(self, indicator):
                old_value = getattr(self, indicator)
                new_value = old_value + effect
                
                # Aplica com validação de limites
                if self.set_indicator_value(indicator, new_value):
                    applied_effects[indicator] = {
                        'old': old_value,
                        'effect': effect,
                        'new': getattr(self, indicator)
                    }
        
        # Aplica efeitos nos recursos
        resource_effects = decision.get_resource_effects()
        for resource_attr, effect in resource_effects.items():
            if hasattr(self, resource_attr):
                old_value = getattr(self, resource_attr)
                new_value = max(0, old_value + effect)  # Recursos não podem ser negativos
                setattr(self, resource_attr, new_value)
                applied_effects[resource_attr] = {
                    'old': old_value,
                    'effect': effect,
                    'new': new_value
                }
        
        # Aplica pontuação ideológica (sistema oculto)
        self.economic_ideology = max(-100, min(100, self.economic_ideology + decision.economic_score))
        self.social_ideology = max(-100, min(100, self.social_ideology + decision.social_score))
        self.political_ideology = max(-100, min(100, self.political_ideology + decision.political_score))
        
        # Registra no histórico
        history_entry = StateDecisionHistory(
            state_id=self.id,
            decision_id=decision.id,
            cycle_taken=self.cycle_count,
            effects_applied=applied_effects
        )
        
        db.session.add(history_entry)
        
        return applied_effects
    
    def get_available_decisions(self, limit=3):
        """Retorna decisões disponíveis para o estado"""
        from .political_decision import PoliticalDecision, StateDecisionHistory
        
        # Busca decisões que podem ser tomadas
        all_decisions = PoliticalDecision.query.filter_by(active=True).all()
        available = []
        
        for decision in all_decisions:
            if decision.can_be_taken(self):
                # Verifica se não foi tomada recentemente (últimos 5 ciclos)
                recent_decision = StateDecisionHistory.query.filter_by(
                    state_id=self.id,
                    decision_id=decision.id
                ).filter(
                    StateDecisionHistory.cycle_taken > self.cycle_count - 5
                ).first()
                
                if not recent_decision:
                    available.append(decision)
        
        # Retorna até 3 decisões aleatórias
        import random
        if len(available) > limit:
            available = random.sample(available, limit)
        
        return available
    
    def get_ideology_classification(self):
        """Retorna a classificação ideológica detalhada do estado"""
        # Eixo Econômico
        if self.economic_ideology < -50:
            economic = "Comunista"
            economic_desc = "Estado controla totalmente a economia"
        elif self.economic_ideology < -25:
            economic = "Socialista"
            economic_desc = "Forte intervenção estatal na economia"
        elif self.economic_ideology < -10:
            economic = "Social-Democrata"
            economic_desc = "Economia mista com foco social"
        elif self.economic_ideology < 10:
            economic = "Misto"
            economic_desc = "Equilibrio entre estado e mercado"
        elif self.economic_ideology < 25:
            economic = "Liberal"
            economic_desc = "Mercado livre com regulação mínima"
        elif self.economic_ideology < 50:
            economic = "Neoliberal"
            economic_desc = "Mercado totalmente livre"
        else:
            economic = "Ultraliberal"
            economic_desc = "Estado mínimo, mercado absoluto"
        
        # Eixo Social
        if self.social_ideology < -50:
            social = "Revolucionário"
            social_desc = "Mudanças sociais radicais"
        elif self.social_ideology < -25:
            social = "Progressista"
            social_desc = "Avanços em direitos sociais"
        elif self.social_ideology < -10:
            social = "Liberal Social"
            social_desc = "Liberdades individuais amplas"
        elif self.social_ideology < 10:
            social = "Moderado"
            social_desc = "Equilibrio entre tradição e mudança"
        elif self.social_ideology < 25:
            social = "Conservador"
            social_desc = "Preservação de valores tradicionais"
        elif self.social_ideology < 50:
            social = "Tradicionalista"
            social_desc = "Forte apego às tradições"
        else:
            social = "Reacionário"
            social_desc = "Retorno a valores do passado"
        
        # Eixo Político
        if self.political_ideology < -50:
            political = "Anarquista"
            political_desc = "Estado mínimo ou inexistente"
        elif self.political_ideology < -25:
            political = "Libertário"
            political_desc = "Máxima liberdade individual"
        elif self.political_ideology < -10:
            political = "Democrático"
            political_desc = "Participação popular ampla"
        elif self.political_ideology < 10:
            political = "Republicano"
            political_desc = "Instituições democráticas sólidas"
        elif self.political_ideology < 25:
            political = "Autoritário"
            political_desc = "Poder concentrado no executivo"
        elif self.political_ideology < 50:
            political = "Totalitário"
            political_desc = "Controle total sobre a sociedade"
        else:
            political = "Ditatorial"
            political_desc = "Supressão completa de liberdades"
        
        # Classificação composta baseada na combinação
        full_classification = self._get_composite_classification(economic, social, political)
        
        return {
            'economic': economic,
            'social': social,
            'political': political,
            'economic_desc': economic_desc,
            'social_desc': social_desc,
            'political_desc': political_desc,
            'full_classification': full_classification,
            'composite_type': self._get_ideology_type(),
            'scores': {
                'economic': round(self.economic_ideology, 1),
                'social': round(self.social_ideology, 1),
                'political': round(self.political_ideology, 1)
            },
            'tendencies': self._get_ideology_tendencies()
        }
    
    def _get_composite_classification(self, economic, social, political):
        """Gera classificação composta baseada na combinação ideológica"""
        # Classificações especiais baseadas em combinações conhecidas
        if economic == "Socialista" and social == "Progressista" and political in ["Democrático", "Republicano"]:
            return "Social-Democracia Nórdica"
        elif economic == "Liberal" and social == "Progressista" and political == "Democrático":
            return "Liberalismo Progressista"
        elif economic == "Neoliberal" and social == "Conservador" and political == "Republicano":
            return "Conservadorismo Liberal"
        elif economic == "Comunista" and political == "Totalitário":
            return "Comunismo de Estado"
        elif economic == "Ultraliberal" and political == "Libertário":
            return "Anarcocapitalismo"
        elif social == "Tradicionalista" and political == "Autoritário":
            return "Conservadorismo Autoritário"
        elif economic == "Misto" and social == "Moderado" and political == "Republicano":
            return "Centro Democrático"
        else:
            return f"{economic} {social} {political}"
    
    def _get_ideology_type(self):
        """Determina o tipo geral da ideologia"""
        avg_score = (self.economic_ideology + self.social_ideology + self.political_ideology) / 3
        
        if avg_score < -30:
            return "Esquerda Radical"
        elif avg_score < -10:
            return "Esquerda"
        elif avg_score < 10:
            return "Centro"
        elif avg_score < 30:
            return "Direita"
        else:
            return "Direita Radical"
    
    def _get_ideology_tendencies(self):
        """Identifica tendências ideológicas específicas"""
        tendencies = []
        
        # Tendências econômicas
        if self.economic_ideology < -40:
            tendencies.append("Estatização da economia")
        elif self.economic_ideology > 40:
            tendencies.append("Privatização extrema")
        
        # Tendências sociais
        if self.social_ideology < -40:
            tendencies.append("Revolução cultural")
        elif self.social_ideology > 40:
            tendencies.append("Fundamentalismo tradicional")
        
        # Tendências políticas
        if self.political_ideology < -40:
            tendencies.append("Descentralização radical")
        elif self.political_ideology > 40:
            tendencies.append("Concentração de poder")
        
        # Combinações perigosas
        if self.political_ideology > 30 and self.social_ideology > 30:
            tendencies.append("Risco autoritário")
        
        if self.economic_ideology < -30 and self.political_ideology > 30:
            tendencies.append("Socialismo autoritário")
        
        return tendencies
    
    def get_decision_history(self, limit=10):
        """Retorna histórico de decisões tomadas"""
        from .political_decision import StateDecisionHistory, PoliticalDecision
        
        history = db.session.query(StateDecisionHistory, PoliticalDecision).join(
            PoliticalDecision, StateDecisionHistory.decision_id == PoliticalDecision.id
        ).filter(
            StateDecisionHistory.state_id == self.id
        ).order_by(
            StateDecisionHistory.taken_at.desc()
        ).limit(limit).all()
        
        result = []
        for hist, decision in history:
            result.append({
                'decision': decision.to_dict(),
                'taken_at': hist.taken_at.isoformat(),
                'cycle_taken': hist.cycle_taken,
                'effects_applied': hist.get_effects_applied()
            })
        
        return result
    
    def check_ideology_events(self):
        """Verifica e dispara eventos baseados na ideologia atual"""
        from models.ideology_event import IdeologyEvent, StateEventHistory
        
        # Busca eventos que podem ser disparados
        possible_events = IdeologyEvent.query.filter_by(active=True).all()
        triggered_events = []
        
        for event in possible_events:
            if event.can_trigger(self):
                # Verifica se o evento não ocorreu recentemente (últimos 10 ciclos)
                recent_event = StateEventHistory.query.filter_by(
                    state_id=self.id,
                    event_id=event.id
                ).filter(
                    StateEventHistory.cycle_occurred > self.cycle_count - 10
                ).first()
                
                if not recent_event:
                    # Aplica o evento
                    effects = self.apply_ideology_event(event)
                    triggered_events.append({
                        'event': event.to_dict(),
                        'effects': effects
                    })
        
        return triggered_events
    
    def apply_ideology_event(self, event):
        """Aplica um evento ideológico ao estado"""
        from models.ideology_event import StateEventHistory
        
        # Aplica efeitos nos indicadores
        indicator_effects = event.get_indicator_effects()
        applied_effects = {}
        
        for indicator, effect in indicator_effects.items():
            if hasattr(self, indicator):
                old_value = getattr(self, indicator)
                new_value = old_value + effect
                
                # Aplica com validação de limites
                if self.set_indicator_value(indicator, new_value):
                    applied_effects[indicator] = {
                        'old': old_value,
                        'effect': effect,
                        'new': getattr(self, indicator)
                    }
        
        # Aplica efeitos nos recursos
        resource_effects = event.get_resource_effects()
        for resource_attr, effect in resource_effects.items():
            if hasattr(self, resource_attr):
                old_value = getattr(self, resource_attr)
                new_value = max(0, old_value + effect)
                setattr(self, resource_attr, new_value)
                applied_effects[resource_attr] = {
                    'old': old_value,
                    'effect': effect,
                    'new': new_value
                }
        
        # Registra no histórico
        ideology_snapshot = self.get_ideology_classification()
        history_entry = StateEventHistory(
            state_id=self.id,
            event_id=event.id,
            cycle_occurred=self.cycle_count,
            effects_applied=applied_effects,
            ideology_snapshot=ideology_snapshot
        )
        
        db.session.add(history_entry)
        
        return applied_effects
    
    def get_event_history(self, limit=10):
        """Retorna histórico de eventos ideológicos"""
        from models.ideology_event import StateEventHistory, IdeologyEvent
        
        history = db.session.query(StateEventHistory, IdeologyEvent).join(
            IdeologyEvent, StateEventHistory.event_id == IdeologyEvent.id
        ).filter(
            StateEventHistory.state_id == self.id
        ).order_by(
            StateEventHistory.occurred_at.desc()
        ).limit(limit).all()
        
        result = []
        for hist, event in history:
            result.append({
                'event': event.to_dict(),
                'occurred_at': hist.occurred_at.isoformat(),
                'cycle_occurred': hist.cycle_occurred,
                'effects_applied': hist.get_effects_applied(),
                'ideology_at_time': hist.get_ideology_snapshot()
            })
        
        return result
    
    def check_random_events(self):
        """Verifica e dispara eventos aleatórios"""
        from models.random_event import RandomEvent, StateRandomEventHistory
        
        # Busca eventos que podem ser disparados
        possible_events = RandomEvent.query.filter_by(active=True).all()
        triggered_events = []
        
        for event in possible_events:
            if event.can_trigger(self):
                # Aplica o evento
                effects = self.apply_random_event(event)
                triggered_events.append({
                    'event': event.to_dict(),
                    'effects': effects
                })
        
        return triggered_events
    
    def apply_random_event(self, event):
        """Aplica um evento aleatório ao estado"""
        from models.random_event import StateRandomEventHistory
        
        # Obtém efeitos ajustados para este estado
        indicator_effects, resource_effects = event.get_effects_for_state(self)
        applied_effects = {}
        
        # Aplica efeitos nos indicadores
        for indicator, effect in indicator_effects.items():
            if hasattr(self, indicator):
                old_value = getattr(self, indicator)
                new_value = old_value + effect
                
                # Aplica com validação de limites
                if self.set_indicator_value(indicator, new_value):
                    applied_effects[indicator] = {
                        'old': old_value,
                        'effect': effect,
                        'new': getattr(self, indicator)
                    }
        
        # Aplica efeitos nos recursos
        for resource_attr, effect in resource_effects.items():
            if hasattr(self, resource_attr):
                old_value = getattr(self, resource_attr)
                new_value = max(0, old_value + effect)
                setattr(self, resource_attr, new_value)
                applied_effects[resource_attr] = {
                    'old': old_value,
                    'effect': effect,
                    'new': new_value
                }
        
        # Registra no histórico
        state_snapshot = {
            'cycle': self.cycle_count,
            'overall_score': self.calculate_overall_score(),
            'region': self.region
        }
        
        history_entry = StateRandomEventHistory(
            state_id=self.id,
            event_id=event.id,
            cycle_occurred=self.cycle_count,
            duration_remaining=event.duration_cycles,
            effects_applied=applied_effects,
            state_snapshot=state_snapshot
        )
        
        db.session.add(history_entry)
        
        return applied_effects
    
    def get_random_event_history(self, limit=10):
        """Retorna histórico de eventos aleatórios"""
        from models.random_event import StateRandomEventHistory, RandomEvent
        
        history = db.session.query(StateRandomEventHistory, RandomEvent).join(
            RandomEvent, StateRandomEventHistory.event_id == RandomEvent.id
        ).filter(
            StateRandomEventHistory.state_id == self.id
        ).order_by(
            StateRandomEventHistory.occurred_at.desc()
        ).limit(limit).all()
        
        result = []
        for hist, event in history:
            result.append({
                'event': event.to_dict(),
                'occurred_at': hist.occurred_at.isoformat(),
                'cycle_occurred': hist.cycle_occurred,
                'duration_remaining': hist.duration_remaining,
                'effects_applied': hist.get_effects_applied(),
                'state_at_time': hist.get_state_snapshot()
            })
        
        return result
    
    def get_indicator_value(self, indicator_name):
        """Obtém o valor de um indicador específico"""
        if hasattr(self, indicator_name):
            return getattr(self, indicator_name)
        return None
    
    def set_indicator_value(self, indicator_name, value):
        """Define o valor de um indicador com validação de limites"""
        try:
            config_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'indicators_config.json')
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            # Encontra a configuração do indicador
            indicator_config = None
            for category, indicators in config.items():
                if indicator_name in indicators:
                    indicator_config = indicators[indicator_name]
                    break
            
            if indicator_config and hasattr(self, indicator_name):
                # Aplica limites mínimo e máximo
                min_val = indicator_config['min_value']
                max_val = indicator_config['max_value']
                clamped_value = max(min_val, min(max_val, value))
                
                setattr(self, indicator_name, clamped_value)
                return True
            
            return False
        except Exception as e:
            print(f"Erro ao definir indicador {indicator_name}: {e}")
            return False
    
    def apply_changes(self, changes_dict):
        """Aplica múltiplas mudanças nos indicadores"""
        applied_changes = {}
        
        for indicator_name, change_value in changes_dict.items():
            current_value = self.get_indicator_value(indicator_name)
            if current_value is not None:
                new_value = current_value + change_value
                if self.set_indicator_value(indicator_name, new_value):
                    applied_changes[indicator_name] = {
                        'old_value': current_value,
                        'change': change_value,
                        'new_value': self.get_indicator_value(indicator_name)
                    }
        
        return applied_changes
    
    def add_to_history(self, cycle_data):
        """Adiciona dados do ciclo ao histórico"""
        try:
            history = json.loads(self.indicators_history) if self.indicators_history else []
            
            cycle_entry = {
                'cycle': self.cycle_count,
                'timestamp': datetime.utcnow().isoformat(),
                'indicators': self.get_all_indicators(),
                'changes': cycle_data.get('changes', {}),
                'news': cycle_data.get('news', [])
            }
            
            history.append(cycle_entry)
            
            # Mantém apenas os últimos 100 ciclos
            if len(history) > 100:
                history = history[-100:]
            
            self.indicators_history = json.dumps(history)
        except Exception as e:
            print(f"Erro ao adicionar ao histórico: {e}")
    
    def get_history(self, limit=10):
        """Obtém o histórico de ciclos"""
        try:
            history = json.loads(self.indicators_history) if self.indicators_history else []
            return history[-limit:] if limit else history
        except Exception as e:
            print(f"Erro ao obter histórico: {e}")
            return []
    
    def calculate_overall_score(self):
        """Calcula uma pontuação geral do estado baseada em todos os indicadores"""
        try:
            config_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'indicators_config.json')
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            total_score = 0
            indicator_count = 0
            
            for category, indicators in config.items():
                for indicator_name, indicator_config in indicators.items():
                    if hasattr(self, indicator_name):
                        current_value = getattr(self, indicator_name)
                        min_val = indicator_config['min_value']
                        max_val = indicator_config['max_value']
                        
                        # Normaliza o valor para 0-100
                        normalized = ((current_value - min_val) / (max_val - min_val)) * 100
                        
                        # Se o indicador é inverso (menor é melhor), inverte a pontuação
                        if indicator_config.get('inverse', False):
                            normalized = 100 - normalized
                        
                        total_score += normalized
                        indicator_count += 1
            
            return round(total_score / indicator_count, 2) if indicator_count > 0 else 0
        except Exception as e:
            print(f"Erro ao calcular pontuação geral: {e}")
            return 0
    
    def to_dict(self):
        """Converte o estado para dicionário"""
        return {
            'id': self.id,
            'name': self.name,
            'region': self.region,
            'government_type': self.government_type,
            'indicators': self.get_all_indicators(),
            'resources': self.get_all_resources(),
            'ideology': self.get_ideology_classification(),
            'overall_score': self.calculate_overall_score(),
            'simulation': {
                'cycle_count': self.cycle_count,
                'last_cycle': self.last_cycle.isoformat() if self.last_cycle else None,
                'simulation_active': self.simulation_active,
                'cycle_interval': self.cycle_interval
            },
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def to_simple_dict(self):
        """Versão simplificada para listagens"""
        return {
            'id': self.id,
            'name': self.name,
            'region': self.region,
            'government_type': self.government_type,
            'overall_score': self.calculate_overall_score(),
            'cycle_count': self.cycle_count,
            'simulation_active': self.simulation_active
        }
    
    @staticmethod
    def get_regions():
        """Retorna as regiões disponíveis"""
        return [
            'Norte',
            'Nordeste', 
            'Centro-Oeste',
            'Sudeste',
            'Sul'
        ]
    
    @staticmethod
    def get_government_types():
        """Retorna os tipos de governo disponíveis"""
        return [
            'Democracia',
            'Tecnocracia',
            'Coronelismo',
            'Populismo',
            'Autoritarismo'
        ]


    def advance_cycle(self):
        """Avança um ciclo de simulação"""
        import random
        
        # Incrementa contador de ciclos
        self.cycle_count += 1
        self.last_cycle = datetime.utcnow()
        
        # Aplica mudanças aleatórias nos indicadores (simulação básica)
        indicators = [
            'pib_per_capita', 'desemprego', 'inflacao', 'arrecadacao',
            'alfabetizacao', 'anos_estudo', 'evasao_escolar', 'nota_enem',
            'expectativa_vida', 'mortalidade_infantil', 'cobertura_sus', 'fila_atendimento',
            'homicidios', 'crimes_patrimoniais', 'efetivo_policial', 'confianca_policia',
            'agua_potavel', 'esgoto_tratado', 'energia_eletrica', 'vias_urbanas_boas', 
            'internet_banda_larga', 'transporte_publico', 'urbanizacao'
        ]
        
        for indicator in indicators:
            if hasattr(self, indicator):
                current_value = getattr(self, indicator)
                
                # Mudança aleatória entre -2 e +2
                change = random.uniform(-2.0, 2.0)
                new_value = current_value + change
                
                # Aplica limites básicos
                if indicator in ['desemprego', 'inflacao', 'evasao_escolar', 'mortalidade_infantil', 
                               'fila_atendimento', 'homicidios', 'crimes_patrimoniais']:
                    # Indicadores "ruins" - limite inferior 0
                    new_value = max(0, new_value)
                else:
                    # Indicadores "bons" - limite inferior 0
                    new_value = max(0, new_value)
                
                # Limite superior geral
                if indicator == 'pib_per_capita':
                    new_value = min(100000, new_value)
                elif indicator == 'arrecadacao':
                    new_value = min(50000, new_value)
                elif indicator == 'nota_enem':
                    new_value = min(1000, max(200, new_value))
                elif indicator == 'expectativa_vida':
                    new_value = min(90, new_value)
                elif indicator == 'anos_estudo':
                    new_value = min(15, new_value)
                else:
                    new_value = min(100, new_value)
                
                setattr(self, indicator, new_value)
        
        # Atualiza recursos econômicos baseado nos novos indicadores
        self.calculate_resource_production()
        self.calculate_resource_consumption()
        self.update_resource_stocks()
        
        # Verifica e dispara eventos baseados na ideologia
        triggered_ideology_events = self.check_ideology_events()
        
        # Verifica e dispara eventos aleatórios
        triggered_random_events = self.check_random_events()
        
        return {
            'success': True,
            'triggered_ideology_events': triggered_ideology_events,
            'triggered_random_events': triggered_random_events,
            'total_events': len(triggered_ideology_events) + len(triggered_random_events)
        }

