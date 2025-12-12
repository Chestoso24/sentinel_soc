"""
🎨 Styles - Estilos CSS centralizados para SOC DEFENDER
Contiene todos los estilos CSS reutilizables del sistema
"""

# ============================================
# ESTILOS GLOBALES
# ============================================

GLOBAL_STYLES = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&family=Share+Tech+Mono&family=Rajdhani:wght@400;500;600;700&display=swap');
    
    /* ==========================================
       VARIABLES CSS
       ========================================== */
    :root {
        --color-primary: #00ffff;
        --color-secondary: #ff00ff;
        --color-success: #00ff88;
        --color-warning: #ffaa00;
        --color-danger: #ff4444;
        --color-critical: #ff0000;
        --color-info: #4488ff;
        
        --bg-dark: #0a0a1a;
        --bg-darker: #050510;
        --bg-card: rgba(20, 30, 48, 0.95);
        
        --font-display: 'Orbitron', monospace;
        --font-mono: 'Share Tech Mono', monospace;
        --font-body: 'Rajdhani', sans-serif;
        
        --border-radius: 15px;
        --transition-speed: 0.3s;
    }
    
    /* ==========================================
       FONDO Y LAYOUT
       ========================================== */
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 25%, #0d1b2a 50%, #1a0a2e 75%, #0a0a1a 100%);
        background-size: 400% 400%;
        animation: gradientShift 20s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Grid cyberpunk de fondo */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            linear-gradient(rgba(0, 255, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 255, 0.03) 1px, transparent 1px);
        background-size: 50px 50px;
        pointer-events: none;
        z-index: 0;
    }
    
    /* ==========================================
       TIPOGRAFÍA
       ========================================== */
    h1, h2, h3 {
        font-family: var(--font-display) !important;
        color: var(--color-primary) !important;
        text-shadow: 0 0 10px var(--color-primary);
    }
    
    p, span, div {
        font-family: var(--font-body);
    }
    
    code, pre, .terminal {
        font-family: var(--font-mono) !important;
    }
    
    /* ==========================================
       ANIMACIONES
       ========================================== */
    @keyframes pulse {
        0%, 100% { opacity: 1; box-shadow: 0 0 10px currentColor; }
        50% { opacity: 0.8; box-shadow: 0 0 25px currentColor; }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 5px currentColor; }
        50% { box-shadow: 0 0 20px currentColor, 0 0 40px currentColor; }
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }
    
    @keyframes typing {
        from { width: 0; }
        to { width: 100%; }
    }
    
    @keyframes blink {
        0%, 50% { opacity: 1; }
        51%, 100% { opacity: 0; }
    }
    
    @keyframes scan {
        0% { transform: translateY(-100%); }
        100% { transform: translateY(100%); }
    }
    
    /* ==========================================
       COMPONENTES - TARJETAS
       ========================================== */
    .cyber-card {
        background: linear-gradient(145deg, var(--bg-card), rgba(36, 59, 85, 0.9));
        border-radius: var(--border-radius);
        padding: 25px;
        margin: 15px 0;
        border: 2px solid var(--color-primary);
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.2);
        transition: all var(--transition-speed) ease;
        position: relative;
        overflow: hidden;
    }
    
    .cyber-card::before {
        content: "";
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .cyber-card:hover::before {
        left: 100%;
    }
    
    .cyber-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 40px rgba(0, 255, 255, 0.4);
    }
    
    /* Variantes de tarjetas */
    .card-success {
        border-color: var(--color-success);
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.2);
    }
    
    .card-danger {
        border-color: var(--color-danger);
        box-shadow: 0 0 20px rgba(255, 68, 68, 0.2);
    }
    
    .card-warning {
        border-color: var(--color-warning);
        box-shadow: 0 0 20px rgba(255, 170, 0, 0.2);
    }
    
    .card-critical {
        border-color: var(--color-critical);
        box-shadow: 0 0 20px rgba(255, 0, 0, 0.3);
        animation: pulse 2s infinite;
    }
    
    /* ==========================================
       COMPONENTES - ALERTAS
       ========================================== */
    .alert {
        padding: 20px;
        border-radius: var(--border-radius);
        margin: 15px 0;
        position: relative;
    }
    
    .alert-critical {
        background: linear-gradient(90deg, rgba(255, 0, 0, 0.3), rgba(255, 0, 0, 0.1));
        border: 2px solid var(--color-critical);
        animation: pulse 1.5s infinite;
    }
    
    .alert-warning {
        background: linear-gradient(90deg, rgba(255, 170, 0, 0.2), rgba(255, 170, 0, 0.1));
        border: 2px solid var(--color-warning);
    }
    
    .alert-success {
        background: linear-gradient(90deg, rgba(0, 255, 136, 0.2), rgba(0, 255, 136, 0.1));
        border: 2px solid var(--color-success);
    }
    
    .alert-info {
        background: linear-gradient(90deg, rgba(0, 255, 255, 0.2), rgba(0, 255, 255, 0.1));
        border: 2px solid var(--color-primary);
    }
    
    /* ==========================================
       COMPONENTES - TERMINAL
       ========================================== */
    .terminal {
        background: #000000;
        border: 2px solid var(--color-success);
        border-radius: 10px;
        padding: 20px;
        font-family: var(--font-mono);
        color: var(--color-success);
        max-height: 400px;
        overflow-y: auto;
        position: relative;
    }
    
    .terminal::before {
        content: "● ● ●";
        position: absolute;
        top: 5px;
        left: 10px;
        color: #666;
        font-size: 10px;
        letter-spacing: 3px;
    }
    
    .terminal-line {
        margin: 5px 0;
        font-size: 0.9rem;
        line-height: 1.5;
    }
    
    .terminal-prompt {
        color: var(--color-primary);
    }
    
    .terminal-success {
        color: var(--color-success);
    }
    
    .terminal-error {
        color: var(--color-danger);
    }
    
    .terminal-warning {
        color: var(--color-warning);
    }
    
    /* ==========================================
       COMPONENTES - BOTONES
       ========================================== */
    .stButton > button {
        background: linear-gradient(145deg, rgba(0, 255, 255, 0.2), rgba(0, 255, 255, 0.1));
        border: 2px solid var(--color-primary);
        color: var(--color-primary);
        font-family: var(--font-display);
        font-weight: 600;
        padding: 12px 30px;
        border-radius: 25px;
        transition: all var(--transition-speed) ease;
        text-transform: uppercase;
        letter-spacing: 2px;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: "";
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        background: var(--color-primary);
        border-radius: 50%;
        transform: translate(-50%, -50%);
        transition: width 0.5s, height 0.5s;
        z-index: -1;
    }
    
    .stButton > button:hover {
        background: var(--color-primary);
        color: #000;
        box-shadow: 0 0 30px rgba(0, 255, 255, 0.5);
        transform: translateY(-3px);
    }
    
    .stButton > button:hover::before {
        width: 300px;
        height: 300px;
    }
    
    /* ==========================================
       COMPONENTES - MÉTRICAS
       ========================================== */
    .metric-box {
        background: rgba(0, 0, 0, 0.5);
        border: 1px solid var(--color-primary);
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        transition: all var(--transition-speed) ease;
    }
    
    .metric-box:hover {
        border-color: var(--color-success);
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.3);
    }
    
    .metric-value {
        font-family: var(--font-display);
        font-size: 2.5rem;
        font-weight: 700;
        color: var(--color-primary);
        text-shadow: 0 0 10px var(--color-primary);
    }
    
    .metric-label {
        font-family: var(--font-mono);
        font-size: 0.85rem;
        color: #888;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 5px;
    }
    
    /* ==========================================
       COMPONENTES - BARRA DE SALUD
       ========================================== */
    .health-bar-container {
        background: rgba(0, 0, 0, 0.5);
        border-radius: 15px;
        padding: 5px;
        border: 2px solid #333;
        margin: 10px 0;
    }
    
    .health-bar {
        height: 25px;
        border-radius: 10px;
        transition: width 0.3s ease, background 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .health-bar::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        animation: scan 2s linear infinite;
    }
    
    .health-high {
        background: linear-gradient(90deg, var(--color-success), #00cc66);
    }
    
    .health-medium {
        background: linear-gradient(90deg, var(--color-warning), #ff8800);
    }
    
    .health-low {
        background: linear-gradient(90deg, var(--color-danger), #cc0000);
    }
    
    /* ==========================================
       COMPONENTES - TIMELINE
       ========================================== */
    .timeline-event {
        padding: 15px 20px;
        margin: 10px 0;
        border-radius: 0 12px 12px 0;
        font-family: var(--font-mono);
        position: relative;
        animation: slideIn 0.3s ease;
    }
    
    .timeline-event::before {
        content: "";
        position: absolute;
        left: 0;
        top: 0;
        height: 100%;
        width: 4px;
        border-radius: 2px;
    }
    
    /* ==========================================
       COMPONENTES - IOC BOX
       ========================================== */
    .ioc-box {
        background: rgba(255, 0, 0, 0.1);
        border-left: 4px solid var(--color-danger);
        padding: 12px 18px;
        margin: 8px 0;
        font-family: var(--font-mono);
        font-size: 0.9rem;
        color: #ff8888;
        border-radius: 0 10px 10px 0;
        transition: all var(--transition-speed) ease;
    }
    
    .ioc-box:hover {
        background: rgba(255, 0, 0, 0.2);
        padding-left: 25px;
    }
    
    /* ==========================================
       COMPONENTES - SISTEMA/NODO
       ========================================== */
    .system-node {
        background: linear-gradient(145deg, #1a2a3a, #0d1520);
        border: 2px solid var(--color-primary);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        margin: 10px;
        transition: all var(--transition-speed) ease;
    }
    
    .system-node.under-attack {
        border-color: var(--color-critical);
        animation: shake 0.5s infinite;
        box-shadow: 0 0 30px rgba(255, 0, 0, 0.5);
    }
    
    .system-node.protected {
        border-color: var(--color-success);
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.3);
    }
    
    .system-node.offline {
        border-color: #666;
        opacity: 0.5;
    }
    
    /* ==========================================
       COMPONENTES - RESULTADO
       ========================================== */
    .result-victory {
        background: linear-gradient(145deg, rgba(0, 255, 136, 0.2), rgba(0, 255, 136, 0.1));
        border: 3px solid var(--color-success);
        border-radius: 25px;
        padding: 50px;
        text-align: center;
        animation: glow 2s infinite;
    }
    
    .result-defeat {
        background: linear-gradient(145deg, rgba(255, 0, 0, 0.2), rgba(255, 0, 0, 0.1));
        border: 3px solid var(--color-danger);
        border-radius: 25px;
        padding: 50px;
        text-align: center;
    }
    
    /* ==========================================
       COMPONENTES - SIDEBAR
       ========================================== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 10, 26, 0.98), rgba(26, 10, 46, 0.98));
        border-right: 2px solid rgba(0, 255, 255, 0.3);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #fff;
    }
    
    /* ==========================================
       COMPONENTES - INPUTS
       ========================================== */
    .stTextInput > div > div > input {
        background: rgba(0, 0, 0, 0.5) !important;
        border: 1px solid var(--color-primary) !important;
        color: #fff !important;
        font-family: var(--font-mono) !important;
        border-radius: 10px !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: var(--color-success) !important;
        box-shadow: 0 0 10px rgba(0, 255, 136, 0.3) !important;
    }
    
    .stSelectbox > div > div {
        background: rgba(0, 0, 0, 0.5) !important;
        border: 1px solid var(--color-primary) !important;
        border-radius: 10px !important;
    }
    
    /* ==========================================
       COMPONENTES - TABS
       ========================================== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid var(--color-primary);
        border-radius: 10px 10px 0 0;
        color: var(--color-primary);
        font-family: var(--font-mono);
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(0, 255, 255, 0.2);
    }
    
    /* ==========================================
       COMPONENTES - EXPANDER
       ========================================== */
    .streamlit-expanderHeader {
        background: rgba(0, 0, 0, 0.3) !important;
        border: 1px solid var(--color-primary) !important;
        border-radius: 10px !important;
        color: var(--color-primary) !important;
        font-family: var(--font-mono) !important;
    }
    
    /* ==========================================
       COMPONENTES - DATAFRAME
       ========================================== */
    .stDataFrame {
        border: 1px solid var(--color-primary);
        border-radius: 10px;
    }
    
    /* ==========================================
       UTILIDADES
       ========================================== */
    .text-glow {
        text-shadow: 0 0 10px currentColor;
    }
    
    .border-glow {
        box-shadow: 0 0 20px currentColor;
    }
    
    .animate-pulse {
        animation: pulse 2s infinite;
    }
    
    .animate-glow {
        animation: glow 2s infinite;
    }
    
    .animate-shake {
        animation: shake 0.5s infinite;
    }
    
    /* ==========================================
       RESPONSIVE
       ========================================== */
    @media (max-width: 768px) {
        .cyber-card {
            padding: 15px;
            margin: 10px 0;
        }
        
        .metric-value {
            font-size: 1.8rem;
        }
        
        .terminal {
            font-size: 0.8rem;
            padding: 15px;
        }
    }
    
    /* ==========================================
       OCULTAR ELEMENTOS DEFAULT
       ========================================== */
    #MainMenu, footer, header {
        visibility: hidden;
    }
</style>
"""

# ============================================
# ESTILOS ESPECÍFICOS POR MÓDULO
# ============================================

GAME_STYLES = """
<style>
    /* Estilos específicos del juego */
    .game-title {
        font-family: 'Orbitron', monospace;
        font-size: 4rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #00ffff, #ff00ff, #00ffff);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s linear infinite;
        margin-bottom: 20px;
    }
    
    @keyframes shine {
        to { background-position: 200% center; }
    }
    
    .attack-panel {
        background: linear-gradient(145deg, rgba(255,0,0,0.15), rgba(139,0,0,0.25));
        border: 3px solid #ff0000;
        border-radius: 20px;
        padding: 30px;
        margin: 20px 0;
        animation: pulse-danger 1.5s infinite;
    }
    
    @keyframes pulse-danger {
        0%, 100% { box-shadow: 0 0 20px rgba(255,0,0,0.5); }
        50% { box-shadow: 0 0 50px rgba(255,0,0,0.8); }
    }
    
    .action-button {
        background: linear-gradient(145deg, rgba(0,255,255,0.2), rgba(0,255,255,0.1));
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 15px 25px;
        color: #00ffff;
        font-family: 'Share Tech Mono', monospace;
        cursor: pointer;
        transition: all 0.3s ease;
        margin: 5px;
        text-align: center;
    }
    
    .action-button:hover {
        background: #00ffff;
        color: #000;
        box-shadow: 0 0 30px rgba(0,255,255,0.5);
    }
    
    .action-button.correct {
        border-color: #00ff88;
        color: #00ff88;
    }
    
    .action-button.wrong {
        border-color: #ff4444;
        color: #ff4444;
    }
</style>
"""

DASHBOARD_STYLES = """
<style>
    /* Estilos específicos del dashboard */
    .dashboard-header {
        background: linear-gradient(90deg, rgba(0,255,65,0.1), transparent, rgba(0,255,65,0.1));
        border: 1px solid #00ff41;
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 30px;
    }
    
    .cyber-metric {
        background: rgba(0, 255, 65, 0.1);
        border: 1px solid #00ff41;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
    }
    
    .log-entry {
        border-left: 3px solid #00ff41;
        padding: 8px 15px;
        margin: 5px 0;
        background: rgba(0,0,0,0.3);
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.9rem;
    }
    
    .log-entry.alert {
        border-color: #ff4444;
        background: rgba(255,0,0,0.1);
    }
    
    .log-entry.warning {
        border-color: #ffaa00;
        background: rgba(255,170,0,0.1);
    }
</style>
"""

SOC_ADVANCED_STYLES = """
<style>
    /* Estilos específicos del SOC Advanced */
    .ml-panel {
        background: linear-gradient(145deg, rgba(0,255,255,0.1), rgba(0,255,255,0.05));
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 25px;
        margin: 15px 0;
    }
    
    .simulation-active {
        border: 3px solid #ff0000;
        animation: pulse 2s infinite;
    }
    
    .network-node {
        transition: all 0.3s ease;
    }
    
    .network-node:hover {
        transform: scale(1.1);
        filter: brightness(1.3);
    }
    
    .response-guide {
        background: rgba(0,255,136,0.1);
        border-left: 4px solid #00ff88;
        padding: 15px 20px;
        margin: 10px 0;
        border-radius: 0 10px 10px 0;
    }
    
    .response-guide:hover {
        background: rgba(0,255,136,0.2);
        padding-left: 25px;
    }
</style>
"""

# ============================================
# FUNCIONES DE UTILIDAD
# ============================================

def get_all_styles() -> str:
    """Retorna todos los estilos combinados"""
    return GLOBAL_STYLES + GAME_STYLES + DASHBOARD_STYLES + SOC_ADVANCED_STYLES

def get_severity_styles(severity: str) -> dict:
    """Retorna estilos basados en severidad"""
    styles = {
        'low': {'color': '#00ff88', 'bg': 'rgba(0,255,136,0.1)', 'border': '#00ff88'},
        'medium': {'color': '#ffaa00', 'bg': 'rgba(255,170,0,0.1)', 'border': '#ffaa00'},
        'high': {'color': '#ff6600', 'bg': 'rgba(255,102,0,0.1)', 'border': '#ff6600'},
        'critical': {'color': '#ff0000', 'bg': 'rgba(255,0,0,0.15)', 'border': '#ff0000'},
    }
    return styles.get(severity.lower(), styles['medium'])

def create_styled_card(title: str, content: str, card_type: str = 'default') -> str:
    """Crea una tarjeta estilizada"""
    type_styles = {
        'default': ('var(--color-primary)', 'rgba(0,255,255,0.1)'),
        'success': ('var(--color-success)', 'rgba(0,255,136,0.1)'),
        'danger': ('var(--color-danger)', 'rgba(255,68,68,0.1)'),
        'warning': ('var(--color-warning)', 'rgba(255,170,0,0.1)'),
        'info': ('var(--color-info)', 'rgba(68,136,255,0.1)')
    }
    
    border_color, bg_color = type_styles.get(card_type, type_styles['default'])
    
    return f"""
    <div style="
        background: linear-gradient(145deg, {bg_color}, transparent);
        border: 2px solid {border_color};
        border-radius: 15px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 0 20px {border_color}33;
    ">
        <h4 style="color: {border_color}; margin-bottom: 15px;">{title}</h4>
        <div style="color: #ddd;">{content}</div>
    </div>
    """

def create_metric_display(label: str, value: str, delta: str = None, color: str = '#00ffff') -> str:
    """Crea una visualización de métrica"""
    delta_html = f'<div style="color: #888; font-size: 0.85rem; margin-top: 5px;">{delta}</div>' if delta else ''
    
    return f"""
    <div style="
        background: rgba(0,0,0,0.5);
        border: 1px solid {color};
        border-radius: 10px;
        padding: 20px;
        text-align: center;
    ">
        <div style="color: #888; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 2px;">{label}</div>
        <div style="color: {color}; font-size: 2.5rem; font-weight: bold; font-family: 'Orbitron', monospace; text-shadow: 0 0 10px {color};">{value}</div>
        {delta_html}
    </div>
    """

def create_progress_bar(value: int, max_value: int = 100, color: str = '#00ff88') -> str:
    """Crea una barra de progreso"""
    percentage = min(100, max(0, (value / max_value) * 100))
    
    return f"""
    <div style="
        background: rgba(0,0,0,0.5);
        border-radius: 15px;
        padding: 5px;
        border: 2px solid #333;
    ">
        <div style="
            width: {percentage}%;
            height: 25px;
            background: linear-gradient(90deg, {color}, {color}88);
            border-radius: 10px;
            transition: width 0.3s ease;
        "></div>
    </div>
    """

def create_terminal_output(lines: list) -> str:
    """Crea una salida de terminal"""
    lines_html = ""
    for line in lines:
        line_type = line.get('type', 'info')
        colors = {
            'info': '#00ffff',
            'success': '#00ff88',
            'warning': '#ffaa00',
            'error': '#ff4444',
            'critical': '#ff0000'
        }
        color = colors.get(line_type, '#00ff88')
        
        lines_html += f"""
        <div style="margin: 5px 0; font-size: 0.9rem;">
            <span style="color: #666;">[{line.get('time', '')}]</span>
            <span style="color: {color};">{line.get('message', '')}</span>
        </div>
        """
    
    return f"""
    <div style="
        background: #000;
        border: 2px solid #00ff88;
        border-radius: 10px;
        padding: 20px;
        font-family: 'Share Tech Mono', monospace;
        max-height: 300px;
        overflow-y: auto;
    ">
        {lines_html}
    </div>
    """
