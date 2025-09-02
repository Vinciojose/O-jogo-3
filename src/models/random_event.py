from datetime import datetime
import json
import random
from . import db

class RandomEvent(db.Model):
    """
    Eventos aleatórios que podem afetar qualquer estado independente da ideologia
    """
    __tablename__ = 'random_events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    event_type = db.Column(db.String(50), nullable=False)  # disaster, discovery, crisis, boom, neutral
    category = db.Column(db.String(50), nullable=False)    # natural, economic, social, technological, political
    
    # Probabilidade do evento ocorrer (0.0 a 1.0)
    probability = db.Column(db.Float, default=0.05)
    
    # Efeitos do evento
    indicator_effects = db.Column(db.Text, nullable=False)  # JSON
    resource_effects = db.Column(db.Text, default='{}')     # JSON
    
    # Condições para o evento ser disparado
    min_cycle = db.Column(db.Integer, default=0)
    max_cycle = db.Column(db.Integer, default=999)
    required_indicators = db.Column(db.Text, default='{}')  # JSON
    regional_modifier = db.Column(db.Text, default='{}')    # JSON - modificadores por região
    
    # Duração e recorrência
    duration_cycles = db.Column(db.Integer, default=1)     # Quantos ciclos o evento dura
    cooldown_cycles = db.Column(db.Integer, default=20)    # Ciclos antes de poder ocorrer novamente
    
    # Metadados
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    active = db.Column(db.Boolean, default=True)
    
    def __init__(self, title, description, event_type, category, indicator_effects, probability=0.05):
        self.title = title
        self.description = description
        self.event_type = event_type
        self.category = category
        self.indicator_effects = json.dumps(indicator_effects) if isinstance(indicator_effects, dict) else indicator_effects
        self.probability = probability
    
    def get_indicator_effects(self):
        """Retorna os efeitos nos indicadores como dicionário"""
        try:
            return json.loads(self.indicator_effects)
        except:
            return {}
    
    def get_resource_effects(self):
        """Retorna os efeitos nos recursos como dicionário"""
        try:
            return json.loads(self.resource_effects) if self.resource_effects else {}
        except:
            return {}
    
    def get_regional_modifier(self):
        """Retorna modificadores regionais como dicionário"""
        try:
            return json.loads(self.regional_modifier) if self.regional_modifier else {}
        except:
            return {}
    
    def can_trigger(self, state):
        """Verifica se o evento pode ser disparado no estado"""
        # Verifica ciclo
        if not (self.min_cycle <= state.cycle_count <= self.max_cycle):
            return False
        
        # Verifica cooldown
        # Evita import circular - StateRandomEventHistory está definida no mesmo arquivo
        recent_event = StateRandomEventHistory.query.filter_by(
            state_id=state.id,
            event_id=self.id
        ).filter(
            StateRandomEventHistory.cycle_occurred > state.cycle_count - self.cooldown_cycles
        ).first()
        
        if recent_event:
            return False
        
        # Verifica requisitos de indicadores
        requirements = json.loads(self.required_indicators) if self.required_indicators else {}
        for indicator, condition in requirements.items():
            if hasattr(state, indicator):
                current_value = getattr(state, indicator)
                
                # Avalia condição simples
                if condition.startswith('>='):
                    if not (current_value >= float(condition[2:])):
                        return False
                elif condition.startswith('<='):
                    if not (current_value <= float(condition[2:])):
                        return False
                elif condition.startswith('>'):
                    if not (current_value > float(condition[1:])):
                        return False
                elif condition.startswith('<'):
                    if not (current_value < float(condition[1:])):
                        return False
        
        # Aplica modificador regional na probabilidade
        regional_modifiers = self.get_regional_modifier()
        probability = self.probability
        if state.region in regional_modifiers:
            probability *= regional_modifiers[state.region]
        
        # Teste de probabilidade
        return random.random() < probability
    
    def get_effects_for_state(self, state):
        """Retorna os efeitos ajustados para o estado específico"""
        base_indicator_effects = self.get_indicator_effects()
        base_resource_effects = self.get_resource_effects()
        
        # Aplica modificadores regionais nos efeitos
        regional_modifiers = self.get_regional_modifier()
        if state.region in regional_modifiers:
            modifier = regional_modifiers[state.region]
            
            # Modifica efeitos dos indicadores
            adjusted_indicator_effects = {}
            for indicator, effect in base_indicator_effects.items():
                adjusted_indicator_effects[indicator] = effect * modifier
            
            # Modifica efeitos dos recursos
            adjusted_resource_effects = {}
            for resource, effect in base_resource_effects.items():
                adjusted_resource_effects[resource] = effect * modifier
            
            return adjusted_indicator_effects, adjusted_resource_effects
        
        return base_indicator_effects, base_resource_effects
    
    def to_dict(self):
        """Converte para dicionário"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'event_type': self.event_type,
            'category': self.category,
            'indicator_effects': self.get_indicator_effects(),
            'resource_effects': self.get_resource_effects(),
            'probability': self.probability,
            'duration_cycles': self.duration_cycles,
            'cooldown_cycles': self.cooldown_cycles
        }

class StateRandomEventHistory(db.Model):
    """
    Histórico de eventos aleatórios que ocorreram em cada estado
    """
    __tablename__ = 'state_random_event_history'
    
    id = db.Column(db.Integer, primary_key=True)
    state_id = db.Column(db.Integer, db.ForeignKey('states_advanced.id'), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('random_events.id'), nullable=False)
    
    # Quando ocorreu
    occurred_at = db.Column(db.DateTime, default=datetime.utcnow)
    cycle_occurred = db.Column(db.Integer, nullable=False)
    
    # Duração do evento
    duration_remaining = db.Column(db.Integer, default=1)
    
    # Efeitos aplicados (para histórico)
    effects_applied = db.Column(db.Text)  # JSON
    
    # Estado dos indicadores no momento do evento
    state_snapshot = db.Column(db.Text)  # JSON
    
    def __init__(self, state_id, event_id, cycle_occurred, duration_remaining=1, effects_applied=None, state_snapshot=None):
        self.state_id = state_id
        self.event_id = event_id
        self.cycle_occurred = cycle_occurred
        self.duration_remaining = duration_remaining
        self.effects_applied = json.dumps(effects_applied) if effects_applied else '{}'
        self.state_snapshot = json.dumps(state_snapshot) if state_snapshot else '{}'
    
    def get_effects_applied(self):
        """Retorna os efeitos aplicados como dicionário"""
        try:
            return json.loads(self.effects_applied) if self.effects_applied else {}
        except:
            return {}
    
    def get_state_snapshot(self):
        """Retorna o snapshot do estado como dicionário"""
        try:
            return json.loads(self.state_snapshot) if self.state_snapshot else {}
        except:
            return {}

