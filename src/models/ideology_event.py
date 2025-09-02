from datetime import datetime
import json
import random
from . import db

class IdeologyEvent(db.Model):
    """
    Eventos que são disparados baseados na ideologia do estado
    """
    __tablename__ = 'ideology_events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    event_type = db.Column(db.String(50), nullable=False)  # positive, negative, neutral
    
    # Condições ideológicas para o evento ser disparado
    economic_min = db.Column(db.Float, default=-100.0)
    economic_max = db.Column(db.Float, default=100.0)
    social_min = db.Column(db.Float, default=-100.0)
    social_max = db.Column(db.Float, default=100.0)
    political_min = db.Column(db.Float, default=-100.0)
    political_max = db.Column(db.Float, default=100.0)
    
    # Probabilidade do evento ocorrer (0.0 a 1.0)
    probability = db.Column(db.Float, default=0.1)
    
    # Efeitos do evento
    indicator_effects = db.Column(db.Text, nullable=False)  # JSON
    resource_effects = db.Column(db.Text, default='{}')     # JSON
    
    # Requisitos adicionais
    min_cycle = db.Column(db.Integer, default=0)
    required_indicators = db.Column(db.Text, default='{}')  # JSON
    
    # Metadados
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    active = db.Column(db.Boolean, default=True)
    
    def __init__(self, title, description, event_type, indicator_effects, probability=0.1):
        self.title = title
        self.description = description
        self.event_type = event_type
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
    
    def can_trigger(self, state):
        """Verifica se o evento pode ser disparado no estado"""
        # Verifica ciclo mínimo
        if state.cycle_count < self.min_cycle:
            return False
        
        # Verifica condições ideológicas
        if not (self.economic_min <= state.economic_ideology <= self.economic_max):
            return False
        if not (self.social_min <= state.social_ideology <= self.social_max):
            return False
        if not (self.political_min <= state.political_ideology <= self.political_max):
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
        
        # Teste de probabilidade
        return random.random() < self.probability
    
    def to_dict(self):
        """Converte para dicionário"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'event_type': self.event_type,
            'indicator_effects': self.get_indicator_effects(),
            'resource_effects': self.get_resource_effects(),
            'probability': self.probability
        }

class StateEventHistory(db.Model):
    """
    Histórico de eventos ideológicos que ocorreram em cada estado
    """
    __tablename__ = 'state_event_history'
    
    id = db.Column(db.Integer, primary_key=True)
    state_id = db.Column(db.Integer, db.ForeignKey('states_advanced.id'), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('ideology_events.id'), nullable=False)
    
    # Quando ocorreu
    occurred_at = db.Column(db.DateTime, default=datetime.utcnow)
    cycle_occurred = db.Column(db.Integer, nullable=False)
    
    # Efeitos aplicados (para histórico)
    effects_applied = db.Column(db.Text)  # JSON
    
    # Ideologia no momento do evento
    ideology_snapshot = db.Column(db.Text)  # JSON da classificação ideológica
    
    def __init__(self, state_id, event_id, cycle_occurred, effects_applied=None, ideology_snapshot=None):
        self.state_id = state_id
        self.event_id = event_id
        self.cycle_occurred = cycle_occurred
        self.effects_applied = json.dumps(effects_applied) if effects_applied else '{}'
        self.ideology_snapshot = json.dumps(ideology_snapshot) if ideology_snapshot else '{}'
    
    def get_effects_applied(self):
        """Retorna os efeitos aplicados como dicionário"""
        try:
            return json.loads(self.effects_applied) if self.effects_applied else {}
        except:
            return {}
    
    def get_ideology_snapshot(self):
        """Retorna o snapshot da ideologia como dicionário"""
        try:
            return json.loads(self.ideology_snapshot) if self.ideology_snapshot else {}
        except:
            return {}

