from datetime import datetime
import json
from . import db

class PoliticalDecision(db.Model):
    """
    Modelo de Decisões Políticas - decisões que o jogador pode tomar
    """
    __tablename__ = 'political_decisions'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)  # economia, saude, educacao, etc
    
    # Efeitos nos indicadores (JSON)
    indicator_effects = db.Column(db.Text, nullable=False)  # {"pib_per_capita": 2.5, "desemprego": -1.0}
    
    # Efeitos nos recursos (JSON)
    resource_effects = db.Column(db.Text, default='{}')  # {"alimentos_producao": 1000}
    
    # Pontuação ideológica (sistema oculto)
    economic_score = db.Column(db.Float, default=0.0)  # -10 (comunista) a +10 (neoliberal)
    social_score = db.Column(db.Float, default=0.0)    # -10 (progressista) a +10 (conservador)
    political_score = db.Column(db.Float, default=0.0) # -10 (anarquista) a +10 (totalitário)
    
    # Requisitos para aparecer
    min_cycle = db.Column(db.Integer, default=0)
    required_indicators = db.Column(db.Text, default='{}')  # {"pib_per_capita": ">30000"}
    
    # Metadados
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    active = db.Column(db.Boolean, default=True)
    
    def __init__(self, title, description, category, indicator_effects, 
                 economic_score=0.0, social_score=0.0, political_score=0.0):
        self.title = title
        self.description = description
        self.category = category
        self.indicator_effects = json.dumps(indicator_effects) if isinstance(indicator_effects, dict) else indicator_effects
        self.economic_score = economic_score
        self.social_score = social_score
        self.political_score = political_score
    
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
    
    def get_required_indicators(self):
        """Retorna os requisitos de indicadores como dicionário"""
        try:
            return json.loads(self.required_indicators) if self.required_indicators else {}
        except:
            return {}
    
    def can_be_taken(self, state):
        """Verifica se a decisão pode ser tomada pelo estado"""
        # Verifica ciclo mínimo
        if state.cycle_count < self.min_cycle:
            return False
        
        # Verifica requisitos de indicadores
        requirements = self.get_required_indicators()
        for indicator, condition in requirements.items():
            if hasattr(state, indicator):
                current_value = getattr(state, indicator)
                
                # Avalia condição simples (ex: ">30000", "<50", ">=75")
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
                elif condition.startswith('='):
                    if not (current_value == float(condition[1:])):
                        return False
        
        return True
    
    def to_dict(self):
        """Converte para dicionário"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'indicator_effects': self.get_indicator_effects(),
            'resource_effects': self.get_resource_effects(),
            'ideology': {
                'economic': self.economic_score,
                'social': self.social_score,
                'political': self.political_score
            }
        }

class StateDecisionHistory(db.Model):
    """
    Histórico de decisões tomadas por cada estado
    """
    __tablename__ = 'state_decision_history'
    
    id = db.Column(db.Integer, primary_key=True)
    state_id = db.Column(db.Integer, db.ForeignKey('states_advanced.id'), nullable=False)
    decision_id = db.Column(db.Integer, db.ForeignKey('political_decisions.id'), nullable=False)
    
    # Quando foi tomada
    taken_at = db.Column(db.DateTime, default=datetime.utcnow)
    cycle_taken = db.Column(db.Integer, nullable=False)
    
    # Efeitos aplicados (para histórico)
    effects_applied = db.Column(db.Text)  # JSON dos efeitos que foram aplicados
    
    def __init__(self, state_id, decision_id, cycle_taken, effects_applied=None):
        self.state_id = state_id
        self.decision_id = decision_id
        self.cycle_taken = cycle_taken
        self.effects_applied = json.dumps(effects_applied) if effects_applied else '{}'
    
    def get_effects_applied(self):
        """Retorna os efeitos aplicados como dicionário"""
        try:
            return json.loads(self.effects_applied) if self.effects_applied else {}
        except:
            return {}

