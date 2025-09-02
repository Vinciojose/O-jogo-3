// BrasilSim MVP - JavaScript
const API_BASE = '';
let currentStateId = null;

// Utilitários
function showMessage(message, type = 'success') {
    const messagesDiv = document.getElementById('messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = type;
    messageDiv.textContent = message;
    messagesDiv.appendChild(messageDiv);
    
    setTimeout(() => {
        messageDiv.remove();
    }, 5000);
}

function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'k';
    }
    return num.toFixed(1);
}

function formatResource(value, unit) {
    if (unit.includes('ton') || unit.includes('barris') || unit.includes('L') || unit.includes('m³')) {
        return formatNumber(value);
    }
    return value.toFixed(1);
}

// Criação de Estado
async function createState() {
    const name = document.getElementById('stateName').value.trim();
    const region = document.getElementById('stateRegion').value;
    const government_type = document.getElementById('stateGovernment').value;

    if (!name) {
        showMessage('Por favor, digite um nome para o estado', 'error');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/api/states`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                name: name,
                region: region,
                government_type: government_type
            })
        });

        const result = await response.json();
        
        if (result.success) {
            showMessage(`Estado "${name}" criado com sucesso!`);
            document.getElementById('stateName').value = '';
            currentStateId = result.state.id;
            loadGameState();
        } else {
            showMessage('Erro ao criar estado: ' + result.error, 'error');
        }
    } catch (error) {
        showMessage('Erro de conexão: ' + error.message, 'error');
    }
}

// Carregar Estados Existentes
async function loadExistingStates() {
    try {
        const response = await fetch(`${API_BASE}/api/states`);
        const result = await response.json();
        
        const statesListSection = document.getElementById('statesListSection');
        const statesList = document.getElementById('statesList');
        
        if (result.success && result.states.length > 0) {
            statesListSection.classList.remove('hidden');
            
            statesList.innerHTML = result.states.map(state => `
                <div class="card" style="margin-bottom: 15px;">
                    <h3>${state.name}</h3>
                    <p><strong>Região:</strong> ${state.region} | <strong>Governo:</strong> ${state.government_type}</p>
                    <p><strong>Score:</strong> ${state.overall_score.toFixed(1)} | <strong>Ciclos:</strong> ${state.cycle_count}</p>
                    <button class="btn" onclick="selectState(${state.id})">Selecionar Estado</button>
                </div>
            `).join('');
        } else {
            showMessage('Nenhum estado encontrado. Crie um estado primeiro!', 'error');
        }
    } catch (error) {
        showMessage('Erro ao carregar estados: ' + error.message, 'error');
    }
}

// Selecionar Estado
function selectState(stateId) {
    currentStateId = stateId;
    loadGameState();
}

// Carregar Estado do Jogo
async function loadGameState() {
    if (!currentStateId) return;

    try {
        // Esconder seções de criação e mostrar jogo
        document.getElementById('createStateSection').classList.add('hidden');
        document.getElementById('statesListSection').classList.add('hidden');
        document.getElementById('gameSection').classList.remove('hidden');

        // Carregar dados do estado
        await Promise.all([
            loadStateInfo(),
            loadIndicators(),
            loadResources(),
            loadIdeology()
        ]);

    } catch (error) {
        showMessage('Erro ao carregar estado: ' + error.message, 'error');
    }
}

// Carregar Informações do Estado
async function loadStateInfo() {
    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}`);
        const result = await response.json();
        
        if (result.success) {
            const state = result.state;
            document.getElementById('currentStateName').textContent = state.name;
            document.getElementById('currentStateDetails').textContent = 
                `${state.region} • ${state.government_type} • Score: ${state.overall_score.toFixed(1)} • Ciclo: ${state.cycle_count}`;
        }
    } catch (error) {
        console.error('Erro ao carregar info do estado:', error);
    }
}

// Carregar Indicadores
async function loadIndicators() {
    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}`);
        const result = await response.json();
        
        if (result.success) {
            const indicators = result.indicators;
            const indicatorsGrid = document.getElementById('indicatorsGrid');
            
            let html = '';
            Object.entries(indicators).forEach(([category, categoryIndicators]) => {
                Object.entries(categoryIndicators).forEach(([key, indicator]) => {
                    html += `
                        <div class="indicator">
                            <h4>${indicator.name}</h4>
                            <div class="value">${indicator.value} ${indicator.unit}</div>
                        </div>
                    `;
                });
            });
            
            indicatorsGrid.innerHTML = html;
        }
    } catch (error) {
        console.error('Erro ao carregar indicadores:', error);
    }
}

// Carregar Recursos
async function loadResources() {
    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}/resources`);
        const result = await response.json();
        
        if (result.success) {
            const resources = result.resources;
            const resourcesGrid = document.getElementById('resourcesGrid');
            
            let html = '';
            Object.entries(resources).forEach(([key, resource]) => {
                const balance = resource.production - resource.consumption;
                const balanceColor = balance >= 0 ? '#38a169' : '#e53e3e';
                const balanceText = balance >= 0 ? '+' + formatResource(balance, resource.unit) : formatResource(balance, resource.unit);
                
                html += `
                    <div class="resource">
                        <h4>${resource.name}</h4>
                        <div class="production">+${formatResource(resource.production, resource.unit)}</div>
                        <div class="consumption">-${formatResource(resource.consumption, resource.unit)}</div>
                        <div style="color: ${balanceColor}; font-weight: bold; margin-top: 5px;">
                            ${balanceText} ${resource.unit}
                        </div>
                    </div>
                `;
            });
            
            resourcesGrid.innerHTML = html;
        }
    } catch (error) {
        console.error('Erro ao carregar recursos:', error);
    }
}

// Carregar Ideologia
async function loadIdeology() {
    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}/ideology-detailed`);
        const result = await response.json();
        
        if (result.success) {
            const ideology = result.ideology;
            
            document.getElementById('ideologyClassification').textContent = ideology.full_classification;
            
            const ideologyScores = document.getElementById('ideologyScores');
            ideologyScores.innerHTML = `
                <div class="ideology-score">
                    <div><strong>Econômico</strong></div>
                    <div>${ideology.economic}</div>
                    <div style="font-size: 0.8em;">${ideology.scores.economic}</div>
                </div>
                <div class="ideology-score">
                    <div><strong>Social</strong></div>
                    <div>${ideology.social}</div>
                    <div style="font-size: 0.8em;">${ideology.scores.social}</div>
                </div>
                <div class="ideology-score">
                    <div><strong>Político</strong></div>
                    <div>${ideology.political}</div>
                    <div style="font-size: 0.8em;">${ideology.scores.political}</div>
                </div>
            `;
        }
    } catch (error) {
        console.error('Erro ao carregar ideologia:', error);
    }
}

// Avançar Ciclo
async function advanceCycle() {
    if (!currentStateId) return;

    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}/advance`, {
            method: 'POST'
        });
        const result = await response.json();
        
        if (result.success) {
            let message = result.message;
            
            if (result.total_events > 0) {
                message += ` • ${result.events_summary}`;
                showMessage(`${message} - Eventos disparados!`);
            } else {
                showMessage(message);
            }
            
            // Recarregar dados
            await loadGameState();
        } else {
            showMessage('Erro ao avançar ciclo: ' + result.error, 'error');
        }
    } catch (error) {
        showMessage('Erro de conexão: ' + error.message, 'error');
    }
}

// Carregar Decisões
async function loadDecisions() {
    if (!currentStateId) return;

    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}/decisions`);
        const result = await response.json();
        
        if (result.success) {
            const decisions = result.decisions;
            const decisionsSection = document.getElementById('decisionsSection');
            const decisionsList = document.getElementById('decisionsList');
            
            if (decisions.length > 0) {
                let html = '';
                decisions.forEach(decision => {
                    const effects = Object.entries(decision.indicator_effects)
                        .map(([key, value]) => `${key}: ${value > 0 ? '+' : ''}${value}`)
                        .join(', ');
                    
                    html += `
                        <div class="decision" onclick="makeDecision(${decision.id})">
                            <h4>${decision.title}</h4>
                            <p>${decision.description}</p>
                            <div class="effects">Efeitos: ${effects}</div>
                        </div>
                    `;
                });
                
                decisionsList.innerHTML = html;
                decisionsSection.classList.remove('hidden');
            } else {
                showMessage('Nenhuma decisão disponível no momento', 'error');
            }
        }
    } catch (error) {
        showMessage('Erro ao carregar decisões: ' + error.message, 'error');
    }
}

// Tomar Decisão
async function makeDecision(decisionId) {
    if (!currentStateId) return;

    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}/decisions/${decisionId}`, {
            method: 'POST'
        });
        const result = await response.json();
        
        if (result.success) {
            showMessage(`Decisão "${result.message.split('"')[1]}" aplicada com sucesso!`);
            
            // Esconder decisões e recarregar dados
            document.getElementById('decisionsSection').classList.add('hidden');
            await loadGameState();
        } else {
            showMessage('Erro ao aplicar decisão: ' + result.error, 'error');
        }
    } catch (error) {
        showMessage('Erro de conexão: ' + error.message, 'error');
    }
}

// Carregar Todos os Eventos
async function loadAllEvents() {
    if (!currentStateId) return;

    try {
        const response = await fetch(`${API_BASE}/api/states/${currentStateId}/all-events`);
        const result = await response.json();
        
        if (result.success) {
            const events = result.all_events;
            const eventsSection = document.getElementById('eventsSection');
            const eventsList = document.getElementById('eventsList');
            
            if (events.length > 0) {
                let html = '';
                events.forEach(event => {
                    const eventClass = event.event_category;
                    const date = new Date(event.occurred_at).toLocaleDateString('pt-BR');
                    
                    html += `
                        <div class="event ${eventClass}">
                            <h4>${event.event.title}</h4>
                            <p>${event.event.description}</p>
                            <div class="meta">
                                ${eventClass === 'ideology' ? '🏛️ Ideológico' : '🎲 Aleatório'} • 
                                Ciclo ${event.cycle_occurred} • ${date}
                            </div>
                        </div>
                    `;
                });
                
                eventsList.innerHTML = html;
                eventsSection.classList.remove('hidden');
            } else {
                showMessage('Nenhum evento ocorreu ainda', 'error');
            }
        }
    } catch (error) {
        showMessage('Erro ao carregar eventos: ' + error.message, 'error');
    }
}

// Reset do Jogo
function resetGame() {
    currentStateId = null;
    document.getElementById('gameSection').classList.add('hidden');
    document.getElementById('createStateSection').classList.remove('hidden');
    document.getElementById('statesListSection').classList.add('hidden');
    document.getElementById('decisionsSection').classList.add('hidden');
    document.getElementById('eventsSection').classList.add('hidden');
    
    // Limpar campos
    document.getElementById('stateName').value = '';
    document.getElementById('stateRegion').value = 'Norte';
    document.getElementById('stateGovernment').value = 'Democracia';
}

// Inicialização
window.onload = function() {
    console.log('BrasilSim MVP carregado!');
};

