"""
🛡️ SOC DEFENDER - Sistema Integrado de Ciberseguridad
Menú Principal con navegación a todos los módulos
"""

import streamlit as st
import time
from datetime import datetime

# ============================================
# CONFIGURACIÓN DE PÁGINA
# ============================================
st.set_page_config(
    page_title="🛡️ SOC DEFENDER - Centro de Ciberseguridad",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# ESTILOS CSS PRINCIPALES
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&family=Share+Tech+Mono&family=Rajdhani:wght@400;500;600;700&display=swap');
    
    /* FONDO PRINCIPAL */
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 25%, #0d1b2a 50%, #1a0a2e 75%, #0a0a1a 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* GRID CYBERPUNK */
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
    
    /* TÍTULO PRINCIPAL HOLOGRÁFICO */
    .main-title {
        font-family: 'Orbitron', monospace;
        font-size: 4rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #00ffff, #ff00ff, #00ff88, #00ffff);
        background-size: 300% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 4s linear infinite;
        text-shadow: 0 0 50px rgba(0, 255, 255, 0.5);
        margin-bottom: 10px;
        letter-spacing: 5px;
    }
    
    @keyframes shine {
        to { background-position: 300% center; }
    }
    
    /* SUBTÍTULO */
    .subtitle {
        text-align: center;
        color: #00ffff;
        font-family: 'Share Tech Mono', monospace;
        font-size: 1.3rem;
        letter-spacing: 8px;
        text-transform: uppercase;
        margin-bottom: 50px;
        opacity: 0.9;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.5);
    }
    
    /* TARJETAS DE MÓDULOS 3D */
    .module-card {
        background: linear-gradient(145deg, rgba(20, 30, 48, 0.95), rgba(36, 59, 85, 0.95));
        border-radius: 25px;
        padding: 40px 30px;
        margin: 20px 10px;
        border: 3px solid;
        cursor: pointer;
        transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
        min-height: 400px;
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
    }
    
    .module-card::before {
        content: "";
        position: absolute;
        top: -100%;
        left: -100%;
        width: 300%;
        height: 300%;
        background: linear-gradient(45deg, transparent, rgba(255, 255, 255, 0.1), transparent);
        transform: rotate(45deg);
        transition: all 0.5s;
    }
    
    .module-card:hover::before {
        animation: cardShimmer 1.5s infinite;
    }
    
    @keyframes cardShimmer {
        0% { transform: translateX(-100%) rotate(45deg); }
        100% { transform: translateX(100%) rotate(45deg); }
    }
    
    .module-card:hover {
        transform: translateY(-20px) scale(1.03);
    }
    
    /* Colores específicos por módulo */
    .module-game {
        border-color: #ff00ff;
        box-shadow: 0 10px 40px rgba(255, 0, 255, 0.3);
    }
    .module-game:hover {
        box-shadow: 0 25px 80px rgba(255, 0, 255, 0.5);
    }
    
    .module-sentinel {
        border-color: #00ff88;
        box-shadow: 0 10px 40px rgba(0, 255, 136, 0.3);
    }
    .module-sentinel:hover {
        box-shadow: 0 25px 80px rgba(0, 255, 136, 0.5);
    }
    
    .module-soc {
        border-color: #00ffff;
        box-shadow: 0 10px 40px rgba(0, 255, 255, 0.3);
    }
    .module-soc:hover {
        box-shadow: 0 25px 80px rgba(0, 255, 255, 0.5);
    }
    
    .module-tutorial {
        border-color: #ffaa00;
        box-shadow: 0 10px 40px rgba(255, 170, 0, 0.3);
    }
    .module-tutorial:hover {
        box-shadow: 0 25px 80px rgba(255, 170, 0, 0.5);
    }
    
    /* ICONOS DE MÓDULOS */
    .module-icon {
        font-size: 5rem;
        margin-bottom: 20px;
        filter: drop-shadow(0 0 30px currentColor);
    }
    
    .module-title {
        font-family: 'Orbitron', monospace;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 15px;
        letter-spacing: 2px;
    }
    
    .module-desc {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.1rem;
        opacity: 0.85;
        line-height: 1.6;
        margin-bottom: 20px;
    }
    
    .module-features {
        text-align: left;
        font-size: 0.95rem;
        opacity: 0.75;
        margin-top: auto;
    }
    
    .module-features li {
        margin: 8px 0;
        list-style: none;
    }
    
    /* BADGE DE ESTADO */
    .status-badge {
        position: absolute;
        top: 20px;
        right: 20px;
        padding: 8px 15px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .badge-live {
        background: linear-gradient(90deg, #00ff88, #00cc66);
        color: #000;
        animation: pulse-badge 2s infinite;
    }
    
    .badge-new {
        background: linear-gradient(90deg, #ff00ff, #cc00cc);
        color: #fff;
    }
    
    .badge-beta {
        background: linear-gradient(90deg, #ffaa00, #ff8800);
        color: #000;
    }
    
    @keyframes pulse-badge {
        0%, 100% { box-shadow: 0 0 10px rgba(0, 255, 136, 0.5); }
        50% { box-shadow: 0 0 25px rgba(0, 255, 136, 0.8); }
    }
    
    /* ESTADÍSTICAS DEL SISTEMA */
    .stats-bar {
        background: rgba(0, 0, 0, 0.5);
        border: 1px solid rgba(0, 255, 255, 0.3);
        border-radius: 15px;
        padding: 20px 40px;
        margin: 40px 0;
        display: flex;
        justify-content: space-around;
        flex-wrap: wrap;
    }
    
    .stat-item {
        text-align: center;
        padding: 10px 30px;
    }
    
    .stat-value {
        font-family: 'Orbitron', monospace;
        font-size: 2.5rem;
        font-weight: 700;
        color: #00ffff;
        text-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
    }
    
    .stat-label {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.9rem;
        color: #888;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 5px;
    }
    
    /* FOOTER */
    .footer {
        text-align: center;
        padding: 30px;
        color: #666;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.85rem;
        border-top: 1px solid rgba(0, 255, 255, 0.2);
        margin-top: 50px;
    }
    
    /* ANIMACIÓN DE CARGA */
    .loading-container {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 200px;
    }
    
    .cyber-loader {
        width: 100px;
        height: 100px;
        border: 4px solid transparent;
        border-top-color: #00ffff;
        border-radius: 50%;
        animation: spin 1s linear infinite;
        position: relative;
    }
    
    .cyber-loader::before {
        content: "";
        position: absolute;
        top: 10px;
        left: 10px;
        right: 10px;
        bottom: 10px;
        border: 4px solid transparent;
        border-top-color: #ff00ff;
        border-radius: 50%;
        animation: spin 0.8s linear infinite reverse;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* TERMINAL DE BIENVENIDA */
    .welcome-terminal {
        background: rgba(0, 0, 0, 0.8);
        border: 2px solid #00ff88;
        border-radius: 15px;
        padding: 25px;
        font-family: 'Share Tech Mono', monospace;
        margin: 30px auto;
        max-width: 800px;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
    }
    
    .terminal-header {
        color: #00ff88;
        font-size: 0.85rem;
        margin-bottom: 15px;
        padding-bottom: 10px;
        border-bottom: 1px solid rgba(0, 255, 136, 0.3);
    }
    
    .terminal-line {
        color: #00ff88;
        margin: 8px 0;
        font-size: 0.95rem;
    }
    
    .terminal-prompt {
        color: #00ffff;
    }
    
    .terminal-success {
        color: #00ff88;
    }
    
    .terminal-warning {
        color: #ffaa00;
    }
    
    /* BOTONES PRINCIPALES */
    .stButton > button {
        background: linear-gradient(145deg, rgba(0, 255, 255, 0.2), rgba(0, 255, 255, 0.1));
        border: 2px solid #00ffff;
        color: #00ffff;
        font-family: 'Orbitron', monospace;
        font-weight: 600;
        padding: 15px 40px;
        border-radius: 30px;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .stButton > button:hover {
        background: #00ffff;
        color: #000;
        box-shadow: 0 0 30px rgba(0, 255, 255, 0.6);
        transform: translateY(-3px);
    }
    
    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 10, 26, 0.98), rgba(26, 10, 46, 0.98));
        border-right: 2px solid rgba(0, 255, 255, 0.3);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #fff;
    }
    
    /* HIDE DEFAULT ELEMENTS */
    #MainMenu, footer, header {visibility: hidden;}
    
    /* RESPONSIVE */
    @media (max-width: 768px) {
        .main-title { font-size: 2.5rem; }
        .module-card { min-height: 300px; padding: 25px 20px; }
        .module-icon { font-size: 3.5rem; }
        .module-title { font-size: 1.3rem; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# INICIALIZACIÓN DEL ESTADO
# ============================================
if 'initialized' not in st.session_state:
    st.session_state.initialized = True
    st.session_state.current_module = None
    st.session_state.user_stats = {
        'sessions': 0,
        'threats_analyzed': 0,
        'missions_completed': 0,
        'xp_total': 0
    }

# ============================================
# SIDEBAR - INFORMACIÓN DEL SISTEMA
# ============================================
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <div style="font-size: 3rem; filter: drop-shadow(0 0 20px #00ffff);">🛡️</div>
        <div style="font-family: 'Orbitron', monospace; font-size: 1.3rem; color: #00ffff; margin-top: 10px;">
            SOC DEFENDER
        </div>
        <div style="font-size: 0.8rem; color: #666; margin-top: 5px;">
            v3.0 INTEGRATED
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Estado del sistema
    st.markdown("### 📊 Estado del Sistema")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 10px; background: rgba(0,255,136,0.1); border-radius: 10px; border: 1px solid #00ff88;">
            <div style="color: #00ff88; font-size: 1.5rem;">●</div>
            <div style="color: #888; font-size: 0.75rem;">ONLINE</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 10px; background: rgba(0,255,255,0.1); border-radius: 10px; border: 1px solid #00ffff;">
            <div style="color: #00ffff; font-size: 1.5rem;">⚡</div>
            <div style="color: #888; font-size: 0.75rem;">12ms</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Navegación rápida
    st.markdown("### 🧭 Navegación Rápida")
    
    if st.button("🎮 Ir al Juego", use_container_width=True, key="nav_game"):
        st.switch_page("pages/1_🎮_SOC_Defender.py")
    
    if st.button("📊 Ver Dashboard", use_container_width=True, key="nav_sentinel"):
        st.switch_page("pages/2_📊_SENTINEL_AI.py")
    
    if st.button("🤖 SOC Avanzado", use_container_width=True, key="nav_soc"):
        st.switch_page("pages/3_🤖_SOC_Advanced.py")
    
    st.markdown("---")
    
    # Información
    st.markdown("### ℹ️ Información")
    st.markdown("""
    <div style="font-size: 0.85rem; color: #888; line-height: 1.6;">
        Sistema integrado de entrenamiento y análisis de ciberseguridad con 
        Machine Learning, visualizaciones 3D y simulaciones de ataques en tiempo real.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Fecha y hora
    st.markdown(f"""
    <div style="text-align: center; color: #666; font-family: 'Share Tech Mono', monospace; font-size: 0.8rem;">
        📅 {datetime.now().strftime('%Y-%m-%d')}<br>
        🕐 {datetime.now().strftime('%H:%M:%S')}
    </div>
    """, unsafe_allow_html=True)

# ============================================
# CONTENIDO PRINCIPAL
# ============================================

# Título principal
st.markdown("""
<div class="main-title">🛡️ SOC DEFENDER</div>
<div class="subtitle">Centro Integrado de Ciberseguridad</div>
""", unsafe_allow_html=True)

# Terminal de bienvenida
st.markdown("""
<div class="welcome-terminal">
    <div class="terminal-header">root@soc-defender:~# system_status</div>
    <div class="terminal-line"><span class="terminal-prompt">[INIT]</span> Cargando módulos del sistema...</div>
    <div class="terminal-line"><span class="terminal-success">[OK]</span> Módulo SENTINEL AI - Dashboard activo</div>
    <div class="terminal-line"><span class="terminal-success">[OK]</span> Módulo SOC Advanced - ML Engine listo</div>
    <div class="terminal-line"><span class="terminal-success">[OK]</span> Módulo SOC Defender Game - Simulador cargado</div>
    <div class="terminal-line"><span class="terminal-warning">[INFO]</span> Esperando selección de módulo...</div>
    <div class="terminal-line"><span class="terminal-prompt">root@soc-defender:~#</span> <span style="animation: blink 1s infinite;">_</span></div>
</div>
<style>
    @keyframes blink { 0%, 50% { opacity: 1; } 51%, 100% { opacity: 0; } }
</style>
""", unsafe_allow_html=True)

# Estadísticas del sistema
st.markdown("""
<div class="stats-bar">
    <div class="stat-item">
        <div class="stat-value">18+</div>
        <div class="stat-label">Tipos de Ataque</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">4</div>
        <div class="stat-label">Escenarios</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">3D</div>
        <div class="stat-label">Visualización</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">ML</div>
        <div class="stat-label">Machine Learning</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Módulos principales
st.markdown("## 🚀 Selecciona un Módulo")

col1, col2 = st.columns(2)

with col1:
    # MÓDULO 1: SOC DEFENDER GAME
    st.markdown("""
    <div class="module-card module-game">
        <span class="status-badge badge-new">🎮 GAMING</span>
        <div class="module-icon" style="color: #ff00ff;">🎮</div>
        <div class="module-title" style="color: #ff00ff;">SOC DEFENDER</div>
        <div class="module-desc" style="color: #ddd;">
            Simulador interactivo tipo videojuego donde defiendes infraestructuras 
            críticas contra ciberataques en tiempo real.
        </div>
        <ul class="module-features" style="color: #aaa;">
            <li>🏦 4 Escenarios: Banco, Hospital, Gobierno, Empresa</li>
            <li>⚔️ 18+ tipos de ataques simulados</li>
            <li>⏱️ Respuesta en tiempo real con temporizador</li>
            <li>🏆 Sistema de puntuación, XP y logros</li>
            <li>📚 Guías educativas post-incidente</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("▶️ JUGAR AHORA", key="btn_game", use_container_width=True):
        st.switch_page("pages/1_🎮_SOC_Defender.py")

with col2:
    # MÓDULO 2: SENTINEL AI
    st.markdown("""
    <div class="module-card module-sentinel">
        <span class="status-badge badge-live">● LIVE DATA</span>
        <div class="module-icon" style="color: #00ff88;">📊</div>
        <div class="module-title" style="color: #00ff88;">SENTINEL AI</div>
        <div class="module-desc" style="color: #ddd;">
            Dashboard de análisis de tráfico de red con detección de anomalías 
            usando Machine Learning y visualizaciones 3D.
        </div>
        <ul class="module-features" style="color: #aaa;">
            <li>🌐 Mapa de red 3D interactivo</li>
            <li>🤖 Isolation Forest para detección</li>
            <li>📈 Análisis de tráfico en tiempo real</li>
            <li>🚨 Alertas automáticas de amenazas</li>
            <li>📤 Exportación de reportes forenses</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("📊 VER DASHBOARD", key="btn_sentinel", use_container_width=True):
        st.switch_page("pages/2_📊_SENTINEL_AI.py")

col3, col4 = st.columns(2)

with col3:
    # MÓDULO 3: SOC ADVANCED
    st.markdown("""
    <div class="module-card module-soc">
        <span class="status-badge badge-beta">🧪 ADVANCED</span>
        <div class="module-icon" style="color: #00ffff;">🤖</div>
        <div class="module-title" style="color: #00ffff;">SOC ADVANCED</div>
        <div class="module-desc" style="color: #ddd;">
            Centro de operaciones avanzado con modelos de ML entrenables, 
            simulador de ataques y visualización 3D de red.
        </div>
        <ul class="module-features" style="color: #aaa;">
            <li>🧠 Entrena tus propios modelos ML</li>
            <li>🎯 Random Forest + Isolation Forest</li>
            <li>🎮 Simulador de escenarios críticos</li>
            <li>🌐 Topología de red 3D</li>
            <li>📋 Centro de respuesta a incidentes</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🤖 ABRIR SOC", key="btn_soc", use_container_width=True):
        st.switch_page("pages/3_🤖_SOC_Advanced.py")

with col4:
    # MÓDULO 4: TUTORIAL Y DOCUMENTACIÓN
    st.markdown("""
    <div class="module-card module-tutorial">
        <span class="status-badge" style="background: #ffaa00; color: #000;">📚 DOCS</span>
        <div class="module-icon" style="color: #ffaa00;">📖</div>
        <div class="module-title" style="color: #ffaa00;">TUTORIAL</div>
        <div class="module-desc" style="color: #ddd;">
            Aprende cómo funcionan los ataques, técnicas de defensa, 
            y cómo usar todas las herramientas del sistema.
        </div>
        <ul class="module-features" style="color: #aaa;">
            <li>📚 Guía completa de tipos de ataque</li>
            <li>🛡️ Técnicas de defensa explicadas</li>
            <li>⌨️ Referencia de comandos SOC</li>
            <li>🎓 Casos de estudio reales</li>
            <li>❓ FAQ y mejores prácticas</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("📖 VER TUTORIAL", key="btn_tutorial", use_container_width=True):
        st.session_state.show_tutorial = True
        st.rerun()

# ============================================
# SECCIÓN DE TUTORIAL (SI ESTÁ ACTIVA)
# ============================================
if st.session_state.get('show_tutorial', False):
    st.markdown("---")
    st.markdown("## 📖 Tutorial Completo del Sistema")
    
    # Botón para cerrar tutorial
    if st.button("❌ Cerrar Tutorial", key="close_tutorial"):
        st.session_state.show_tutorial = False
        st.rerun()
    
    # Tabs del tutorial
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🎯 Introducción",
        "⚔️ Tipos de Ataques",
        "🛡️ Técnicas de Defensa",
        "⌨️ Comandos SOC",
        "🎮 Cómo Jugar"
    ])
    
    with tab1:
        st.markdown("""
        ### 🎯 ¿Qué es SOC DEFENDER?
        
        **SOC DEFENDER** es un sistema integrado de entrenamiento en ciberseguridad que combina:
        
        1. **Simulación de Ataques**: Experimenta ataques reales en un entorno controlado
        2. **Machine Learning**: Aprende cómo los algoritmos detectan amenazas
        3. **Visualización 3D**: Ve cómo se propagan los ataques en una red
        4. **Gamificación**: Aprende jugando y gana puntos por defender correctamente
        
        ---
        
        ### 🏢 ¿Qué es un SOC?
        
        Un **Centro de Operaciones de Seguridad (SOC)** es un equipo centralizado que monitorea, 
        detecta, analiza y responde a incidentes de ciberseguridad las 24 horas del día.
        
        **Roles típicos en un SOC:**
        - 👁️ **Analista Nivel 1**: Monitorea alertas y realiza triaje inicial
        - 🔍 **Analista Nivel 2**: Investiga incidentes escalados
        - 🎯 **Analista Nivel 3**: Threat hunting y análisis forense
        - 👔 **SOC Manager**: Coordina el equipo y reporta a gerencia
        
        ---
        
        ### 📊 Flujo de Trabajo SOC
        
        ```
        1. DETECCIÓN → 2. TRIAJE → 3. ANÁLISIS → 4. CONTENCIÓN → 5. ERRADICACIÓN → 6. RECUPERACIÓN
        ```
        """)
    
    with tab2:
        st.markdown("""
        ### ⚔️ Tipos de Ataques Cubiertos
        
        El sistema simula los siguientes tipos de ataques:
        """)
        
        attacks_info = {
            "🌊 DDoS (Denegación de Servicio)": {
                "desc": "Inunda un servidor con tráfico para hacerlo inaccesible",
                "indicators": "Alto volumen de tráfico, múltiples IPs origen, timeouts",
                "defense": "Rate limiting, CDN, blackholing, scrubbing centers"
            },
            "🔐 Ransomware": {
                "desc": "Malware que cifra archivos y pide rescate",
                "indicators": "Archivos cifrados, notas de rescate, procesos sospechosos",
                "defense": "Aislar sistemas, NO pagar, restaurar backups"
            },
            "💉 SQL Injection": {
                "desc": "Inyecta código SQL en campos de entrada",
                "indicators": "Errores SQL, caracteres especiales en inputs",
                "defense": "Prepared statements, WAF, validación de entrada"
            },
            "🎣 Phishing": {
                "desc": "Engaña usuarios para robar credenciales",
                "indicators": "Dominios similares, URLs sospechosas, urgencia",
                "defense": "Capacitación, filtros de email, MFA"
            },
            "🔨 Fuerza Bruta": {
                "desc": "Prueba muchas contraseñas hasta encontrar la correcta",
                "indicators": "Muchos intentos fallidos, patrones de diccionario",
                "defense": "Lockout policy, CAPTCHA, MFA"
            },
            "🕵️ APT (Amenaza Persistente Avanzada)": {
                "desc": "Atacantes sofisticados con acceso prolongado",
                "indicators": "Beacons C2, movimiento lateral, exfiltración lenta",
                "defense": "Threat hunting, EDR, segmentación de red"
            },
            "💀 Zero-Day": {
                "desc": "Explota vulnerabilidades sin parche conocido",
                "indicators": "Comportamiento anómalo sin firma conocida",
                "defense": "Behavior blocking, sandboxing, rápido parcheo"
            },
            "📡 IoT Exploit": {
                "desc": "Ataca dispositivos IoT con seguridad débil",
                "indicators": "Tráfico anómalo de dispositivos, firmware modificado",
                "defense": "Segmentación, deshabilitar servicios innecesarios"
            }
        }
        
        for attack, info in attacks_info.items():
            with st.expander(attack):
                st.markdown(f"""
                **📝 Descripción:** {info['desc']}
                
                **🔍 Indicadores:** {info['indicators']}
                
                **🛡️ Defensa:** {info['defense']}
                """)
    
    with tab3:
        st.markdown("""
        ### 🛡️ Técnicas de Defensa
        
        #### Defensa en Profundidad
        
        ```
        INTERNET
            ↓
        [FIREWALL PERIMETRAL] ← Primera línea
            ↓
        [IDS/IPS] ← Detección de intrusiones
            ↓
        [WAF] ← Protección de aplicaciones web
            ↓
        [SEGMENTACIÓN DE RED] ← Limita movimiento lateral
            ↓
        [ENDPOINT PROTECTION] ← Protege cada dispositivo
            ↓
        [DATOS CIFRADOS] ← Última línea de defensa
        ```
        
        ---
        
        #### Framework de Respuesta a Incidentes
        
        | Fase | Acciones | Herramientas |
        |------|----------|--------------|
        | **Preparación** | Políticas, entrenamiento, herramientas | SIEM, EDR, Playbooks |
        | **Identificación** | Detectar y confirmar incidente | Logs, alertas, IOCs |
        | **Contención** | Limitar daño, aislar sistemas | Firewall, NAC, EDR |
        | **Erradicación** | Eliminar amenaza completamente | AV, reimagen, parches |
        | **Recuperación** | Restaurar operaciones normales | Backups, verificación |
        | **Lecciones** | Documentar y mejorar | Post-mortem, métricas |
        
        ---
        
        #### Principios Clave
        
        - 🔐 **Mínimo Privilegio**: Solo los permisos necesarios
        - 🧱 **Defensa en Profundidad**: Múltiples capas de seguridad
        - 📊 **Visibilidad**: No puedes proteger lo que no ves
        - 🎯 **Assume Breach**: Actúa como si ya estuvieras comprometido
        - ⚡ **Respuesta Rápida**: El tiempo es crítico
        """)
    
    with tab4:
        st.markdown("""
        ### ⌨️ Comandos SOC Comunes
        
        #### 🌐 Red y Firewall
        ```bash
        # Bloquear IP en firewall
        iptables -A INPUT -s <IP> -j DROP
        
        # Ver conexiones activas
        netstat -tunapl
        
        # Capturar tráfico
        tcpdump -i eth0 -w capture.pcap
        
        # Rate limiting
        iptables -A INPUT -p tcp --dport 80 -m limit --limit 100/min -j ACCEPT
        ```
        
        #### 💻 Endpoint
        ```bash
        # Terminar proceso malicioso
        taskkill /F /IM malware.exe  # Windows
        kill -9 <PID>                 # Linux
        
        # Buscar archivos sospechosos
        find / -name "*.lockbit" -type f
        
        # Ver procesos con conexiones
        lsof -i -P -n
        ```
        
        #### 🔐 Identidad
        ```bash
        # Deshabilitar usuario en AD
        Disable-ADAccount -Identity usuario
        
        # Forzar cambio de contraseña
        Set-ADUser -Identity usuario -ChangePasswordAtLogon \$true
        
        # Revocar sesiones
        Revoke-AzureADUserAllRefreshToken -ObjectId <ID>
        ```
        
        #### 🔍 Forense
        ```bash
        # Capturar memoria RAM
        volatility -f memory.dmp imageinfo
        
        # Analizar logs
        grep -r "failed" /var/log/auth.log
        
        # Buscar IOCs
        yara -r rules.yar /suspicious/folder
        ```
        """)
    
    with tab5:
        st.markdown("""
        ### 🎮 Cómo Jugar SOC DEFENDER
        
        #### 1️⃣ Selecciona un Escenario
        
        Elige entre 4 entornos diferentes:
        - 🏦 **Banco**: Protege sistemas financieros
        - 🏥 **Hospital**: Defiende infraestructura médica crítica
        - 🏛️ **Gobierno**: Protege datos clasificados
        - 🏢 **Empresa**: Defiende propiedad intelectual
        
        #### 2️⃣ Lee el Briefing
        
        Antes de cada misión, verás:
        - Sistemas a defender
        - Amenazas posibles
        - Nivel de dificultad
        
        #### 3️⃣ Responde al Ataque
        
        Cuando comience el ataque:
        - ⏱️ Tienes tiempo limitado
        - ❤️ La salud del sistema baja con el tiempo
        - 🎯 Usa los botones de acción o escribe comandos
        
        #### 4️⃣ Gana Puntos
        
        Tu puntuación depende de:
        - ⚡ **Velocidad**: Más rápido = más puntos
        - ❤️ **Salud**: Más salud restante = más puntos
        - ✅ **Precisión**: Acciones correctas = bonus
        
        #### 🏆 Sistema de Progresión
        
        - Gana **XP** por completar misiones
        - Sube de **Nivel** al acumular XP
        - Desbloquea **Logros** por desafíos especiales
        
        ---
        
        ### 💡 Tips para Principiantes
        
        1. **Lee los IOCs**: Te dicen exactamente qué está pasando
        2. **Prioriza contención**: Primero aísla, luego elimina
        3. **No entres en pánico**: Piensa antes de actuar
        4. **Aprende de los errores**: El análisis post-incidente enseña
        """)

# ============================================
# FOOTER
# ============================================
st.markdown("""
<div class="footer">
    <p>🛡️ SOC DEFENDER v3.0 | Sistema Integrado de Ciberseguridad</p>
    <p>Desarrollado con ❤️ para entrenamiento en seguridad informática</p>
    <p style="margin-top: 10px; font-size: 0.75rem;">
        🔒 Conexión Segura | ⚡ Latencia: 12ms | 🌐 Todos los módulos operativos
    </p>
</div>
""", unsafe_allow_html=True)