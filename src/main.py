import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from models import db
from models.state_advanced import StateAdvanced
from models.political_decision import PoliticalDecision, StateDecisionHistory
from models.ideology_event import IdeologyEvent, StateEventHistory
from models.random_event import RandomEvent, StateRandomEventHistory
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'brasilsim-simple'

# Banco de dados
data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
os.makedirs(data_dir, exist_ok=True)
db_path = os.path.join(data_dir, 'brasilsim_simple.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

# HTML mínimo para testes
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>BrasilSim - Teste</title>
    <style>
        body { font-family: Arial; margin: 20px; }
        .container { max-width: 800px; margin: 0 auto; }
        .form-group { margin: 10px 0; }
        input, select { width: 200px; padding: 5px; }
        button { padding: 10px 20px; margin: 5px; }
        .state-card { border: 1px solid #ccc; padding: 15px; margin: 10px 0; }
        .indicators { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; }
        .indicator { background: #f5f5f5; padding: 10px; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🇧🇷 BrasilSim - Versão de Teste</h1>
        
        <!-- Criar Estado -->
        <div>
            <h2>Criar Estado</h2>
            <div class="form-group">
                <input type="text" id="state-name" placeholder="Nome do Estado">
            </div>
            <div class="form-group">
                <select id="state-region">
                    <option value="">Selecione a Região</option>
                    <option value="Norte">Norte</option>
                    <option value="Nordeste">Nordeste</option>
                    <option value="Centro-Oeste">Centro-Oeste</option>
                    <option value="Sudeste">Sudeste</option>
                    <option value="Sul">Sul</option>
                </select>
            </div>
            <div class="form-group">
                <select id="state-government">
                    <option value="">Tipo de Governo</option>
                    <option value="Democracia">Democracia</option>
                    <option value="Tecnocracia">Tecnocracia</option>
                    <option value="Populismo">Populismo</option>
                    <option value="Conservadorismo">Conservadorismo</option>
                </select>
            </div>
            <button onclick="createState()">Criar Estado</button>
        </div>
        
        <!-- Lista Estados -->
        <div>
            <h2>Estados Existentes</h2>
            <button onclick="loadStates()">Atualizar Lista</button>
            <div id="states-list"></div>
        </div>
        
        <!-- Detalhes do Estado -->
        <div id="state-details" style="display:none;">
            <h2>Detalhes do Estado</h2>
            <div id="state-info"></div>
            <div id="state-indicators" class="indicators"></div>
            <button onclick="advanceCycle()">Avançar Ciclo</button>
        </div>
    </div>

    <script>
        let currentStateId = null;
        
        async function createState() {
            const name = document.getElementById('state-name').value;
            const region = document.getElementById('state-region').value;
            const government = document.getElementById('state-government').value;
            
            if (!name || !region || !government) {
                alert('Preencha todos os campos');
                return;
            }
            
            try {
                const response = await fetch('/api/states', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({name, region, government_type: government})
                });
                
                const data = await response.json();
                if (data.success) {
                    alert('Estado criado com sucesso!');
                    loadStates();
                    document.getElementById('state-name').value = '';
                } else {
                    alert('Erro: ' + data.error);
                }
            } catch (error) {
                alert('Erro de conexão: ' + error);
            }
        }
        
        async function loadStates() {
            try {
                const response = await fetch('/api/states');
                const data = await response.json();
                
                const list = document.getElementById('states-list');
                if (data.success && data.states.length > 0) {
                    list.innerHTML = data.states.map(state => 
                        `<div class="state-card">
                            <h3>${state.name}</h3>
                            <p><strong>Região:</strong> ${state.region}</p>
                            <p><strong>Governo:</strong> ${state.government_type}</p>
                            <p><strong>Score:</strong> ${state.overall_score.toFixed(1)}</p>
                            <p><strong>Ciclos:</strong> ${state.cycle_count}</p>
                            <button onclick="viewState(${state.id})">Ver Detalhes</button>
                        </div>`
                    ).join('');
                } else {
                    list.innerHTML = '<p>Nenhum estado encontrado</p>';
                }
            } catch (error) {
                alert('Erro ao carregar estados: ' + error);
            }
        }
        
        async function viewState(stateId) {
            try {
                const response = await fetch('/api/states/' + stateId);
                const data = await response.json();
                
                if (data.success) {
                    currentStateId = stateId;
                    const state = data.state;
                    
                    document.getElementById('state-info').innerHTML = 
                        `<h3>${state.name}</h3>
                         <p><strong>Região:</strong> ${state.region}</p>
                         <p><strong>Governo:</strong> ${state.government_type}</p>
                         <p><strong>Score Geral:</strong> ${state.overall_score.toFixed(1)}</p>
                         <p><strong>Ciclos:</strong> ${state.cycle_count}</p>`;
                    
                    const indicators = document.getElementById('state-indicators');
                    let indicatorsHTML = '';
                    
                    for (const [category, inds] of Object.entries(state.indicators)) {
                        for (const [name, data] of Object.entries(inds)) {
                            indicatorsHTML += 
                                `<div class="indicator">
                                    <strong>${data.config.display_name}</strong><br>
                                    ${data.value.toFixed(1)}${data.config.unit}
                                </div>`;
                        }
                    }
                    
                    indicators.innerHTML = indicatorsHTML;
                    document.getElementById('state-details').style.display = 'block';
                } else {
                    alert('Erro: ' + data.error);
                }
            } catch (error) {
                alert('Erro ao carregar estado: ' + error);
            }
        }
        
        async function advanceCycle() {
            if (!currentStateId) return;
            
            try {
                const response = await fetch('/api/states/' + currentStateId + '/advance', {
                    method: 'POST'
                });
                
                const data = await response.json();
                if (data.success) {
                    alert('Ciclo avançado!');
                    viewState(currentStateId);
                    loadStates();
                } else {
                    alert('Erro: ' + data.error);
                }
            } catch (error) {
                alert('Erro: ' + error);
            }
        }
        
        // Carrega estados ao iniciar
        loadStates();
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/states', methods=['GET'])
def get_states():
    try:
        states = StateAdvanced.query.all()
        return jsonify({
            'success': True,
            'states': [state.to_simple_dict() for state in states]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states', methods=['POST'])
def create_state():
    try:
        data = request.get_json()
        
        if not data or not all(k in data for k in ['name', 'region', 'government_type']):
            return jsonify({'success': False, 'error': 'Dados incompletos'})
        
        # Verifica se nome já existe
        if StateAdvanced.query.filter_by(name=data['name']).first():
            return jsonify({'success': False, 'error': 'Nome já existe'})
        
        state = StateAdvanced(
            name=data['name'],
            region=data['region'],
            government_type=data['government_type']
        )
        
        db.session.add(state)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Estado criado',
            'state': state.to_simple_dict()
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>')
def get_state(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        return jsonify({
            'success': True,
            'state': state.to_dict()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/advance', methods=['POST'])
def advance_state_cycle(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        old_cycle = state.cycle_count
        result = state.advance_cycle()
        db.session.commit()
        
        response = {
            'success': True,
            'message': f'Ciclo avançado de {old_cycle} para {state.cycle_count}',
            'state': state.to_simple_dict()
        }
        
        # Adiciona eventos disparados se houver
        if result.get('triggered_ideology_events'):
            response['triggered_ideology_events'] = result['triggered_ideology_events']
        
        if result.get('triggered_random_events'):
            response['triggered_random_events'] = result['triggered_random_events']
        
        if result.get('total_events', 0) > 0:
            response['total_events'] = result['total_events']
            response['events_summary'] = f"{len(result.get('triggered_ideology_events', []))} ideológicos, {len(result.get('triggered_random_events', []))} aleatórios"
        
        return jsonify(response)
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/resources')
def get_state_resources(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        return jsonify({
            'success': True,
            'state_name': state.name,
            'resources': state.get_all_resources()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/decisions')
def get_available_decisions(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        decisions = state.get_available_decisions()
        return jsonify({
            'success': True,
            'state_name': state.name,
            'decisions': [decision.to_dict() for decision in decisions]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/decisions/<int:decision_id>', methods=['POST'])
def take_political_decision(state_id, decision_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        decision = PoliticalDecision.query.get(decision_id)
        if not decision:
            return jsonify({'success': False, 'error': 'Decisão não encontrada'})
        
        if not decision.can_be_taken(state):
            return jsonify({'success': False, 'error': 'Decisão não pode ser tomada neste momento'})
        
        # Aplica a decisão
        effects = state.apply_political_decision(decision)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Decisão "{decision.title}" aplicada com sucesso',
            'effects': effects,
            'new_ideology': state.get_ideology_classification()
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/ideology')
def get_state_ideology(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        return jsonify({
            'success': True,
            'state_name': state.name,
            'ideology': state.get_ideology_classification()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/decision-history')
def get_decision_history(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        history = state.get_decision_history()
        return jsonify({
            'success': True,
            'state_name': state.name,
            'decision_history': history
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/events')
def get_event_history(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        events = state.get_event_history()
        return jsonify({
            'success': True,
            'state_name': state.name,
            'event_history': events
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/ideology-detailed')
def get_detailed_ideology(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        ideology = state.get_ideology_classification()
        return jsonify({
            'success': True,
            'state_name': state.name,
            'ideology': ideology,
            'cycle_count': state.cycle_count
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/random-events')
def get_random_event_history(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        events = state.get_random_event_history()
        return jsonify({
            'success': True,
            'state_name': state.name,
            'random_event_history': events
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/states/<int:state_id>/all-events')
def get_all_events_history(state_id):
    try:
        state = StateAdvanced.query.get(state_id)
        if not state:
            return jsonify({'success': False, 'error': 'Estado não encontrado'})
        
        ideology_events = state.get_event_history()
        random_events = state.get_random_event_history()
        
        # Combina e ordena eventos por data
        all_events = []
        
        for event in ideology_events:
            event['event_category'] = 'ideology'
            all_events.append(event)
        
        for event in random_events:
            event['event_category'] = 'random'
            all_events.append(event)
        
        # Ordena por data de ocorrência (mais recente primeiro)
        all_events.sort(key=lambda x: x['occurred_at'], reverse=True)
        
        return jsonify({
            'success': True,
            'state_name': state.name,
            'all_events': all_events,
            'ideology_events_count': len(ideology_events),
            'random_events_count': len(random_events),
            'total_events': len(all_events)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    with app.app_context():
        try:
            db.create_all()
            print("✅ Banco de dados inicializado")
            
            # Popular decisões políticas iniciais se não existirem
            if PoliticalDecision.query.count() == 0:
                from data.initial_decisions import INITIAL_DECISIONS
                
                for decision_data in INITIAL_DECISIONS:
                    decision = PoliticalDecision(
                        title=decision_data['title'],
                        description=decision_data['description'],
                        category=decision_data['category'],
                        indicator_effects=decision_data['indicator_effects'],
                        economic_score=decision_data.get('economic_score', 0.0),
                        social_score=decision_data.get('social_score', 0.0),
                        political_score=decision_data.get('political_score', 0.0)
                    )
                    
                    if 'resource_effects' in decision_data:
                        decision.resource_effects = json.dumps(decision_data['resource_effects'])
                    
                    db.session.add(decision)
                
                db.session.commit()
                print(f"✅ {len(INITIAL_DECISIONS)} decisões políticas adicionadas")
            
            # Popular eventos ideológicos iniciais se não existirem
            if IdeologyEvent.query.count() == 0:
                from data.initial_ideology_events import INITIAL_IDEOLOGY_EVENTS
                
                for event_data in INITIAL_IDEOLOGY_EVENTS:
                    event = IdeologyEvent(
                        title=event_data['title'],
                        description=event_data['description'],
                        event_type=event_data['event_type'],
                        indicator_effects=event_data['indicator_effects'],
                        probability=event_data.get('probability', 0.1)
                    )
                    
                    # Condições ideológicas
                    event.economic_min = event_data.get('economic_min', -100.0)
                    event.economic_max = event_data.get('economic_max', 100.0)
                    event.social_min = event_data.get('social_min', -100.0)
                    event.social_max = event_data.get('social_max', 100.0)
                    event.political_min = event_data.get('political_min', -100.0)
                    event.political_max = event_data.get('political_max', 100.0)
                    
                    # Outros campos
                    event.min_cycle = event_data.get('min_cycle', 0)
                    if 'resource_effects' in event_data:
                        event.resource_effects = json.dumps(event_data['resource_effects'])
                    if 'required_indicators' in event_data:
                        event.required_indicators = event_data['required_indicators']
                    
                    db.session.add(event)
                
                db.session.commit()
                print(f"✅ {len(INITIAL_IDEOLOGY_EVENTS)} eventos ideológicos adicionados")
            
            # Popular eventos aleatórios iniciais se não existirem
            if RandomEvent.query.count() == 0:
                from data.initial_random_events import INITIAL_RANDOM_EVENTS
                
                for event_data in INITIAL_RANDOM_EVENTS:
                    event = RandomEvent(
                        title=event_data['title'],
                        description=event_data['description'],
                        event_type=event_data['event_type'],
                        category=event_data['category'],
                        indicator_effects=event_data['indicator_effects'],
                        probability=event_data.get('probability', 0.05)
                    )
                    
                    # Outros campos
                    event.min_cycle = event_data.get('min_cycle', 0)
                    event.max_cycle = event_data.get('max_cycle', 999)
                    event.duration_cycles = event_data.get('duration_cycles', 1)
                    event.cooldown_cycles = event_data.get('cooldown_cycles', 20)
                    
                    if 'resource_effects' in event_data:
                        event.resource_effects = json.dumps(event_data['resource_effects'])
                    if 'required_indicators' in event_data:
                        event.required_indicators = event_data['required_indicators']
                    if 'regional_modifier' in event_data:
                        event.regional_modifier = event_data['regional_modifier']
                    
                    db.session.add(event)
                
                db.session.commit()
                print(f"✅ {len(INITIAL_RANDOM_EVENTS)} eventos aleatórios adicionados")
            
        except Exception as e:
            print(f"❌ Erro ao inicializar banco: {e}")
    
    print("🚀 BrasilSim Simples iniciando...")
    app.run(host='0.0.0.0', port=5002, debug=True)

