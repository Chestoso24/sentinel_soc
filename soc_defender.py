import streamlit as st
import random
import time
import json
from datetime import datetime
import hashlib

# ============================================
# CONFIGURACIÓN INICIAL DEL JUEGO
# ============================================

st.set_page_config(
    page_title="🛡️ SOC DEFENDER 3D",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# ESTILOS CSS PARA EFECTO 3D Y GAMING
# ============================================

st.markdown("""
<style>
    /* FONDO CYBERPUNK */
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 50%, #0d1b2a 100%);
        background-attachment: fixed;
    }
    
    /* EFECTO DE GRID CYBERPUNK */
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
    
    /* TARJETAS 3D */
    .card-3d {
        background: linear-gradient(145deg, rgba(20, 30, 48, 0.9), rgba(36, 59, 85, 0.9));
        border-radius: 20px;
        padding: 25px;
        margin: 15px 0;
        border: 2px solid rgba(0, 255, 255, 0.3);
        box-shadow: 
            0 10px 40px rgba(0, 255, 255, 0.2),
            0 0 80px rgba(0, 255, 255, 0.1),
            inset 0 1px 0 rgba(255, 255, 255, 0.1);
        transform: perspective(1000px) rotateX(2deg);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .card-3d:hover {
        transform: perspective(1000px) rotateX(0deg) translateY(-10px);
        box-shadow: 
            0 20px 60px rgba(0, 255, 255, 0.4),
            0 0 100px rgba(0, 255, 255, 0.2);
        border-color: #00ffff;
    }
    
    /* TÍTULO PRINCIPAL CON EFECTO NEON */
    .main-title {
        font-size: 3.5rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #00ffff, #ff00ff, #00ffff);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s linear infinite;
        text-shadow: 0 0 30px rgba(0, 255, 255, 0.5);
        margin-bottom: 10px;
        letter-spacing: 3px;
    }
    
    @keyframes shine {
        to { background-position: 200% center; }
    }
    
    /* SUBTÍTULO */
    .subtitle {
        text-align: center;
        color: #00ffff;
        font-size: 1.2rem;
        letter-spacing: 5px;
        text-transform: uppercase;
        margin-bottom: 30px;
        opacity: 0.8;
    }
    
    /* ESCENARIOS 3D */
    .scenario-card {
        background: linear-gradient(145deg, #1a2a3a, #0d1520);
        border-radius: 20px;
        padding: 30px;
        margin: 15px;
        border: 3px solid transparent;
        cursor: pointer;
        transition: all 0.5s ease;
        position: relative;
        overflow: hidden;
        min-height: 280px;
    }
    
    .scenario-card::before {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(0, 255, 255, 0.1), transparent);
        transform: rotate(45deg);
        transition: all 0.5s;
    }
    
    .scenario-card:hover::before {
        animation: shimmer 1.5s infinite;
    }
    
    @keyframes shimmer {
        0% { transform: translateX(-100%) rotate(45deg); }
        100% { transform: translateX(100%) rotate(45deg); }
    }
    
    .scenario-bank { border-color: #00ff88; }
    .scenario-bank:hover { 
        box-shadow: 0 0 50px rgba(0, 255, 136, 0.5);
        transform: translateY(-15px) scale(1.02);
    }
    
    .scenario-hospital { border-color: #ff4444; }
    .scenario-hospital:hover { 
        box-shadow: 0 0 50px rgba(255, 68, 68, 0.5);
        transform: translateY(-15px) scale(1.02);
    }
    
    .scenario-gov { border-color: #4488ff; }
    .scenario-gov:hover { 
        box-shadow: 0 0 50px rgba(68, 136, 255, 0.5);
        transform: translateY(-15px) scale(1.02);
    }
    
    .scenario-empresa { border-color: #ff8800; }
    .scenario-empresa:hover { 
        box-shadow: 0 0 50px rgba(255, 136, 0, 0.5);
        transform: translateY(-15px) scale(1.02);
    }
    
    /* ICONOS GRANDES */
    .scenario-icon {
        font-size: 4rem;
        text-align: center;
        margin-bottom: 15px;
        filter: drop-shadow(0 0 20px currentColor);
    }
    
    .scenario-title {
        font-size: 1.5rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }
    
    .scenario-desc {
        text-align: center;
        opacity: 0.8;
        font-size: 0.95rem;
    }
    
    /* PANEL DE ATAQUE */
    .attack-panel {
        background: linear-gradient(180deg, rgba(255, 0, 0, 0.1), rgba(139, 0, 0, 0.3));
        border: 3px solid #ff0000;
        border-radius: 20px;
        padding: 25px;
        animation: pulse-danger 2s infinite;
        position: relative;
        overflow: hidden;
    }
    
    .attack-panel::before {
        content: "⚠️ ALERTA";
        position: absolute;
        top: -15px;
        left: 50%;
        transform: translateX(-50%);
        background: #ff0000;
        padding: 5px 20px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 0.9rem;
    }
    
    @keyframes pulse-danger {
        0%, 100% { box-shadow: 0 0 20px rgba(255, 0, 0, 0.5); }
        50% { box-shadow: 0 0 50px rgba(255, 0, 0, 0.8); }
    }
    
    /* TERMINAL 3D */
    .terminal-3d {
        background: linear-gradient(180deg, #0a0a0a 0%, #1a1a2e 100%);
        border: 2px solid #00ff00;
        border-radius: 15px;
        padding: 20px;
        font-family: 'Courier New', monospace;
        box-shadow: 
            0 10px 30px rgba(0, 255, 0, 0.3),
            inset 0 0 50px rgba(0, 255, 0, 0.05);
        position: relative;
        overflow: hidden;
    }
    
    .terminal-3d::before {
        content: "● ● ●";
        position: absolute;
        top: 8px;
        left: 15px;
        color: #ff5f56;
        letter-spacing: 5px;
        font-size: 0.7rem;
    }
    
    .terminal-header {
        color: #00ff00;
        font-size: 0.8rem;
        margin-bottom: 15px;
        padding-top: 15px;
        border-bottom: 1px solid rgba(0, 255, 0, 0.3);
        padding-bottom: 10px;
    }
    
    .terminal-content {
        color: #00ff00;
        line-height: 1.8;
        font-size: 0.9rem;
    }
    
    .terminal-command {
        color: #00ffff;
    }
    
    .terminal-warning {
        color: #ffff00;
    }
    
    .terminal-error {
        color: #ff4444;
    }
    
    .terminal-success {
        color: #00ff88;
    }
    
    /* STATS PANEL */
    .stats-panel {
        background: rgba(0, 20, 40, 0.8);
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
    }
    
    .stat-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 0;
        border-bottom: 1px solid rgba(0, 255, 255, 0.2);
    }
    
    .stat-label {
        color: #aaa;
        font-size: 0.9rem;
    }
    
    .stat-value {
        font-size: 1.3rem;
        font-weight: bold;
    }
    
    /* BARRA DE PROGRESO GAMING */
    .progress-gaming {
        background: rgba(0, 0, 0, 0.5);
        border-radius: 10px;
        height: 25px;
        overflow: hidden;
        border: 2px solid rgba(0, 255, 255, 0.3);
        position: relative;
    }
    
    .progress-fill {
        height: 100%;
        border-radius: 8px;
        transition: width 0.5s ease;
        position: relative;
        overflow: hidden;
    }
    
    .progress-fill::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        animation: progress-shine 2s infinite;
    }
    
    @keyframes progress-shine {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* BOTONES GAMING */
    .gaming-btn {
        background: linear-gradient(145deg, #00ffff, #0088ff);
        color: #000;
        border: none;
        padding: 15px 40px;
        border-radius: 30px;
        font-weight: bold;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 5px 20px rgba(0, 255, 255, 0.4);
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .gaming-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(0, 255, 255, 0.6);
    }
    
    .gaming-btn-danger {
        background: linear-gradient(145deg, #ff4444, #cc0000);
        box-shadow: 0 5px 20px rgba(255, 68, 68, 0.4);
    }
    
    .gaming-btn-success {
        background: linear-gradient(145deg, #00ff88, #00cc66);
        box-shadow: 0 5px 20px rgba(0, 255, 136, 0.4);
    }
    
    /* GUÍA DE COMANDOS */
    .command-guide {
        background: linear-gradient(145deg, rgba(0, 50, 80, 0.8), rgba(0, 30, 50, 0.9));
        border: 2px solid #00aaff;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
    }
    
    .command-item {
        background: rgba(0, 0, 0, 0.3);
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        border-left: 4px solid #00ffff;
    }
    
    .command-syntax {
        font-family: 'Courier New', monospace;
        color: #00ff00;
        font-size: 1.1rem;
        margin-bottom: 5px;
    }
    
    .command-desc {
        color: #aaa;
        font-size: 0.9rem;
    }
    
    /* SISTEMA DE INFRAESTRUCTURA VISUAL */
    .infra-container {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
        padding: 20px;
    }
    
    .server-node {
        background: linear-gradient(180deg, #1a2a3a, #0d1520);
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
    }
    
    .server-node.under-attack {
        border-color: #ff0000;
        animation: shake 0.5s infinite;
        box-shadow: 0 0 30px rgba(255, 0, 0, 0.5);
    }
    
    .server-node.protected {
        border-color: #00ff88;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }
    
    .server-icon {
        font-size: 3rem;
        margin-bottom: 10px;
    }
    
    .server-name {
        font-weight: bold;
        margin-bottom: 5px;
    }
    
    .server-status {
        font-size: 0.8rem;
        padding: 5px 10px;
        border-radius: 20px;
        display: inline-block;
    }
    
    .status-online { background: #00ff88; color: #000; }
    .status-warning { background: #ffaa00; color: #000; }
    .status-critical { background: #ff4444; color: #fff; }
    .status-offline { background: #666; color: #fff; }
    
    /* LOGS EN TIEMPO REAL */
    .live-log {
        background: #0a0a0a;
        border: 1px solid #333;
        border-radius: 10px;
        padding: 15px;
        max-height: 300px;
        overflow-y: auto;
        font-family: 'Courier New', monospace;
        font-size: 0.85rem;
    }
    
    .log-entry {
        padding: 5px 0;
        border-bottom: 1px solid #222;
    }
    
    .log-time { color: #666; }
    .log-info { color: #00ffff; }
    .log-warning { color: #ffaa00; }
    .log-error { color: #ff4444; }
    .log-success { color: #00ff88; }
    
    /* MODAL DE VICTORIA/DERROTA */
    .result-modal {
        background: rgba(0, 0, 0, 0.95);
        border-radius: 30px;
        padding: 50px;
        text-align: center;
        border: 3px solid;
        animation: modal-appear 0.5s ease;
    }
    
    .result-victory {
        border-color: #00ff88;
        box-shadow: 0 0 100px rgba(0, 255, 136, 0.5);
    }
    
    .result-defeat {
        border-color: #ff4444;
        box-shadow: 0 0 100px rgba(255, 68, 68, 0.5);
    }
    
    @keyframes modal-appear {
        from { transform: scale(0.5); opacity: 0; }
        to { transform: scale(1); opacity: 1; }
    }
    
    .result-icon {
        font-size: 6rem;
        margin-bottom: 20px;
    }
    
    .result-title {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 20px;
    }
    
    /* SIDEBAR ESTILIZADO */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a0a1a, #1a0a2e);
        border-right: 2px solid rgba(0, 255, 255, 0.2);
    }
    
    /* TABS GAMING */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(0, 0, 0, 0.3);
        padding: 10px;
        border-radius: 15px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(0, 255, 255, 0.1);
        border-radius: 10px;
        color: #00ffff;
        border: 1px solid rgba(0, 255, 255, 0.3);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(145deg, #00ffff, #0088ff);
        color: #000;
    }
    
    /* INPUTS ESTILIZADOS */
    .stTextInput input, .stTextArea textarea {
        background: rgba(0, 20, 40, 0.8) !important;
        border: 2px solid rgba(0, 255, 255, 0.3) !important;
        border-radius: 10px !important;
        color: #00ff00 !important;
        font-family: 'Courier New', monospace !important;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #00ffff !important;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.3) !important;
    }
    
    /* SELECTBOX */
    .stSelectbox > div > div {
        background: rgba(0, 20, 40, 0.8) !important;
        border: 2px solid rgba(0, 255, 255, 0.3) !important;
        border-radius: 10px !important;
    }
    
    /* MÉTRICAS */
    [data-testid="stMetricValue"] {
        color: #00ffff !important;
        font-size: 2rem !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #888 !important;
    }
    
    /* EXPANDER */
    .streamlit-expanderHeader {
        background: rgba(0, 50, 80, 0.5) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(0, 255, 255, 0.3) !important;
    }
    
    /* ANIMACIÓN DE ESCRITURA */
    @keyframes typing {
        from { width: 0; }
        to { width: 100%; }
    }
    
    .typing-effect {
        overflow: hidden;
        white-space: nowrap;
        animation: typing 2s steps(40);
    }
    
    /* MAPA DE RED */
    .network-map {
        background: radial-gradient(circle at center, rgba(0, 50, 80, 0.5), transparent);
        border: 2px solid rgba(0, 255, 255, 0.2);
        border-radius: 20px;
        padding: 30px;
        position: relative;
        min-height: 400px;
    }
    
    /* TOOLTIP GAMING */
    .gaming-tooltip {
        background: rgba(0, 0, 0, 0.9);
        border: 1px solid #00ffff;
        border-radius: 10px;
        padding: 10px 15px;
        font-size: 0.85rem;
    }
    
    /* HIDE STREAMLIT ELEMENTS */
    #MainMenu, footer, header {visibility: hidden;}
    
    /* CUSTOM SCROLLBAR */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #0a0a1a;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #00ffff, #0088ff);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #00ffff;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# BASE DE DATOS DE ESCENARIOS Y ATAQUES
# ============================================

SCENARIOS = {
    "bank": {
        "name": "🏦 Banco Nacional SecureBank",
        "description": "Sistema financiero con millones en transacciones diarias",
        "difficulty": "Difícil",
        "color": "#00ff88",
        "systems": {
            "core_banking": {"name": "Core Banking", "icon": "🏛️", "critical": True},
            "atm_network": {"name": "Red de ATMs", "icon": "🏧", "critical": True},
            "web_portal": {"name": "Portal Web", "icon": "🌐", "critical": False},
            "database": {"name": "Base de Datos", "icon": "🗄️", "critical": True},
            "email_server": {"name": "Servidor Email", "icon": "📧", "critical": False},
            "firewall": {"name": "Firewall Principal", "icon": "🛡️", "critical": True}
        },
        "attacks": ["sql_injection", "ddos", "ransomware", "credential_stuffing", "man_in_middle"]
    },
    "hospital": {
        "name": "🏥 Hospital Central de Emergencias",
        "description": "Centro médico con sistemas de vida críticos",
        "difficulty": "Crítico",
        "color": "#ff4444",
        "systems": {
            "medical_records": {"name": "Historiales Médicos", "icon": "📋", "critical": True},
            "life_support": {"name": "Soporte Vital", "icon": "❤️", "critical": True},
            "pharmacy": {"name": "Sistema Farmacia", "icon": "💊", "critical": True},
            "imaging": {"name": "Imágenes Médicas", "icon": "🩻", "critical": False},
            "admin_network": {"name": "Red Administrativa", "icon": "💼", "critical": False},
            "iot_devices": {"name": "Dispositivos IoT", "icon": "📡", "critical": True}
        },
        "attacks": ["ransomware", "phishing", "iot_exploit", "data_exfiltration", "insider_threat"]
    },
    "government": {
        "name": "🏛️ Centro de Datos Gubernamental",
        "description": "Infraestructura crítica nacional clasificada",
        "difficulty": "Extremo",
        "color": "#4488ff",
        "systems": {
            "classified_db": {"name": "BD Clasificada", "icon": "🔒", "critical": True},
            "citizen_portal": {"name": "Portal Ciudadano", "icon": "👥", "critical": False},
            "internal_comms": {"name": "Comunicaciones", "icon": "📡", "critical": True},
            "backup_center": {"name": "Centro Backup", "icon": "💾", "critical": True},
            "vpn_gateway": {"name": "Gateway VPN", "icon": "🔐", "critical": True},
            "scada": {"name": "Sistema SCADA", "icon": "⚙️", "critical": True}
        },
        "attacks": ["apt", "zero_day", "supply_chain", "dns_hijacking", "watering_hole"]
    },
    "enterprise": {
        "name": "🏢 TechCorp International",
        "description": "Empresa tecnológica con propiedad intelectual valiosa",
        "difficulty": "Medio",
        "color": "#ff8800",
        "systems": {
            "dev_servers": {"name": "Servidores Dev", "icon": "💻", "critical": True},
            "hr_system": {"name": "Sistema RRHH", "icon": "👔", "critical": False},
            "cloud_storage": {"name": "Cloud Storage", "icon": "☁️", "critical": True},
            "crm": {"name": "Sistema CRM", "icon": "📊", "critical": False},
            "wifi_network": {"name": "Red WiFi", "icon": "📶", "critical": False},
            "endpoint_security": {"name": "Endpoint Security", "icon": "🖥️", "critical": True}
        },
        "attacks": ["phishing", "brute_force", "malware", "social_engineering", "credential_theft"]
    }
}

ATTACKS = {
    "sql_injection": {
        "name": "💉 SQL Injection",
        "severity": "Alta",
        "description": "Atacante inyectando código SQL malicioso en formularios de login",
        "indicators": [
            "' OR '1'='1' -- detectado en campo usuario",
            "UNION SELECT detectado en parámetros",
            "Múltiples errores de sintaxis SQL en logs",
            "Intentos de acceso a tablas: users, accounts, transactions"
        ],
        "target_system": "database",
        "solutions": {
            "correct": ["block_ip", "waf_rules", "parameterized_queries", "isolate_db"],
            "commands": {
                "block_ip": "iptables -A INPUT -s {ip} -j DROP",
                "waf_rules": "waf --add-rule 'sql-injection' --action block",
                "parameterized_queries": "# Revisar código: usar PreparedStatement",
                "isolate_db": "network --isolate database --vlan 100"
            }
        },
        "time_limit": 180,
        "damage_rate": 15
    },
    "ddos": {
        "name": "🌊 Ataque DDoS",
        "severity": "Crítica",
        "description": "Ataque de denegación de servicio distribuido desde botnet",
        "indicators": [
            "Tráfico entrante: 50 Gbps (normal: 500 Mbps)",
            "Origen: 150,000+ IPs únicas de múltiples países",
            "Tipo: SYN Flood + HTTP Flood combinado",
            "Servicios web respondiendo con timeout"
        ],
        "target_system": "web_portal",
        "solutions": {
            "correct": ["enable_ddos_protection", "rate_limiting", "geo_blocking", "cdn_activation"],
            "commands": {
                "enable_ddos_protection": "ddos-protect --enable --threshold 10000",
                "rate_limiting": "nginx --rate-limit 100r/s --burst 50",
                "geo_blocking": "firewall --geo-block CN,RU,KP --temporary",
                "cdn_activation": "cdn --activate --scrubbing-center on"
            }
        },
        "time_limit": 120,
        "damage_rate": 25
    },
    "ransomware": {
        "name": "🔐 Ransomware LockBit",
        "severity": "Crítica",
        "description": "Ransomware detectado cifrando archivos en servidores",
        "indicators": [
            "Archivos con extensión .lockbit detectados",
            "Proceso sospechoso: crypt0r.exe consumiendo 100% CPU",
            "Nota de rescate: README_RESTORE.txt en múltiples carpetas",
            "Conexiones salientes a C2: 185.220.101.xxx:443"
        ],
        "target_system": "core_banking",
        "solutions": {
            "correct": ["isolate_network", "kill_process", "block_c2", "restore_backup"],
            "commands": {
                "isolate_network": "network --disconnect --segment infected",
                "kill_process": "taskkill /F /IM crypt0r.exe && rm -rf /tmp/.hidden",
                "block_c2": "firewall --block-outbound 185.220.101.0/24",
                "restore_backup": "backup --restore --point last-clean --verify"
            }
        },
        "time_limit": 90,
        "damage_rate": 40
    },
    "phishing": {
        "name": "🎣 Campaña de Phishing",
        "severity": "Media",
        "description": "Empleados recibiendo correos falsos del 'departamento de TI'",
        "indicators": [
            "Remitente: ti-soporte@securebank-verify.com (dominio falso)",
            "Link malicioso: hxxp://securebank-login.tk/verify",
            "10 empleados han reportado el correo",
            "2 empleados admiten haber ingresado credenciales"
        ],
        "target_system": "email_server",
        "solutions": {
            "correct": ["block_domain", "reset_credentials", "quarantine_emails", "alert_users"],
            "commands": {
                "block_domain": "email-filter --block-domain securebank-verify.com",
                "reset_credentials": "ad --force-reset --users compromised_list.txt",
                "quarantine_emails": "exchange --quarantine --subject 'verificar cuenta'",
                "alert_users": "notify --all-staff --template phishing-alert"
            }
        },
        "time_limit": 240,
        "damage_rate": 10
    },
    "brute_force": {
        "name": "🔨 Ataque de Fuerza Bruta",
        "severity": "Alta",
        "description": "Múltiples intentos de login contra panel de administración",
        "indicators": [
            "50,000+ intentos de login fallidos en 10 minutos",
            "IP origen: 203.0.113.42 (Proxy anónimo)",
            "Objetivo: /admin/login.php usuario 'administrator'",
            "Diccionario detectado: rockyou.txt pattern"
        ],
        "target_system": "web_portal",
        "solutions": {
            "correct": ["block_ip", "enable_captcha", "lockout_policy", "2fa_enforce"],
            "commands": {
                "block_ip": "iptables -A INPUT -s 203.0.113.42 -j DROP",
                "enable_captcha": "webapp --enable-captcha --threshold 3",
                "lockout_policy": "ad --lockout-policy --attempts 5 --duration 30m",
                "2fa_enforce": "auth --require-2fa --scope admin-users"
            }
        },
        "time_limit": 150,
        "damage_rate": 12
    },
    "apt": {
        "name": "🕵️ APT (Amenaza Persistente Avanzada)",
        "severity": "Crítica",
        "description": "Grupo APT29 detectado con presencia prolongada en la red",
        "indicators": [
            "Beacon C2 Cobalt Strike detectado",
            "Movimiento lateral: PSEXEC hacia 5 servidores",
            "Exfiltración lenta: 2GB/día hacia Tor exit nodes",
            "Persistencia: Tarea programada 'WindowsUpdate' falsa"
        ],
        "target_system": "classified_db",
        "solutions": {
            "correct": ["full_isolation", "forensic_capture", "credential_reset_all", "threat_hunt"],
            "commands": {
                "full_isolation": "network --emergency-isolation --preserve-evidence",
                "forensic_capture": "forensics --capture-memory --all-endpoints",
                "credential_reset_all": "ad --global-reset --include-service-accounts",
                "threat_hunt": "edr --threat-hunt --ioc-file apt29_indicators.json"
            }
        },
        "time_limit": 300,
        "damage_rate": 50
    },
    "iot_exploit": {
        "name": "📡 Exploit IoT Médico",
        "severity": "Crítica",
        "description": "Vulnerabilidad en bombas de infusión conectadas a la red",
        "indicators": [
            "CVE-2024-1234 explotado en dispositivos Baxter",
            "Firmware modificado detectado en 3 dispositivos",
            "Comunicaciones anómalas: puerto 23 (telnet) abierto",
            "Posible alteración de dosis en bombas comprometidas"
        ],
        "target_system": "iot_devices",
        "solutions": {
            "correct": ["segment_iot", "disable_telnet", "manual_override", "vendor_patch"],
            "commands": {
                "segment_iot": "network --create-vlan iot-medical --isolate",
                "disable_telnet": "iot-mgmt --disable-service telnet --all-devices",
                "manual_override": "alert --clinical-staff --switch-to-manual",
                "vendor_patch": "patch --apply --vendor baxter --emergency"
            }
        },
        "time_limit": 60,
        "damage_rate": 60
    },
    "zero_day": {
        "name": "💀 Exploit Zero-Day",
        "severity": "Crítica",
        "description": "Exploit desconocido contra vulnerabilidad sin parche",
        "indicators": [
            "Comportamiento anómalo sin firma conocida",
            "EDR reporta: 'Unknown threat - heuristic detection'",
            "Proceso legítimo (svchost.exe) con comportamiento malicioso",
            "Sandbox evasion techniques detectadas"
        ],
        "target_system": "vpn_gateway",
        "solutions": {
            "correct": ["behavior_blocking", "network_isolation", "memory_forensics", "vendor_report"],
            "commands": {
                "behavior_blocking": "edr --behavior-block --aggressive-mode",
                "network_isolation": "firewall --block-all --except management",
                "memory_forensics": "volatility --capture --analyze --yara custom_rules",
                "vendor_report": "ticket --create --vendor --priority critical --attach-samples"
            }
        },
        "time_limit": 120,
        "damage_rate": 45
    },
    "credential_stuffing": {
        "name": "🔑 Credential Stuffing",
        "severity": "Alta",
        "description": "Atacantes usando credenciales filtradas de otras brechas",
        "indicators": [
            "10,000 intentos de login desde 500 IPs diferentes",
            "Tasa de éxito: 2% (200 cuentas comprometidas)",
            "Credenciales coinciden con breach de LinkedIn 2021",
            "Accesos exitosos desde ubicaciones geográficas imposibles"
        ],
        "target_system": "web_portal",
        "solutions": {
            "correct": ["rate_limit_ips", "force_password_reset", "enable_mfa", "check_breach_db"],
            "commands": {
                "rate_limit_ips": "waf --rate-limit 5/min --per-ip --action challenge",
                "force_password_reset": "ad --force-reset --users compromised_list.txt --notify",
                "enable_mfa": "auth --require-mfa --all-users --grace-period 24h",
                "check_breach_db": "haveibeenpwned --check --user-list all_users.txt"
            }
        },
        "time_limit": 200,
        "damage_rate": 18
    },
    "malware": {
        "name": "🦠 Infección de Malware",
        "severity": "Alta",
        "description": "Troyano detectado en múltiples estaciones de trabajo",
        "indicators": [
            "Emotet detectado por firmas AV en 15 equipos",
            "Propagación vía macros en documento Excel adjunto",
            "C2 activo: comunicaciones cada 5 minutos",
            "Módulo de robo de credenciales del navegador activo"
        ],
        "target_system": "endpoint_security",
        "solutions": {
            "correct": ["quarantine_endpoints", "block_macros", "scan_network", "update_signatures"],
            "commands": {
                "quarantine_endpoints": "edr --quarantine --endpoint-list infected.txt",
                "block_macros": "gpo --disable-macros --scope all-workstations",
                "scan_network": "nmap -sV --script malware-scan 192.168.0.0/16",
                "update_signatures": "av --update --force --scan-all"
            }
        },
        "time_limit": 180,
        "damage_rate": 20
    },
    "insider_threat": {
        "name": "👤 Amenaza Interna",
        "severity": "Alta",
        "description": "Empleado descargando datos sensibles antes de renunciar",
        "indicators": [
            "Usuario: jsmith descargando 50GB de OneDrive corporativo",
            "Acceso a carpetas fuera de su departamento",
            "Horario de acceso: 2:00 AM - 5:00 AM (inusual)",
            "RRHH confirma: renuncia presentada hace 3 días"
        ],
        "target_system": "medical_records",
        "solutions": {
            "correct": ["revoke_access", "dlp_block", "preserve_evidence", "hr_coordination"],
            "commands": {
                "revoke_access": "ad --disable-user jsmith --immediate",
                "dlp_block": "dlp --block-transfer --user jsmith --all-channels",
                "preserve_evidence": "forensics --preserve --user jsmith --legal-hold",
                "hr_coordination": "notify --hr --legal --subject 'insider incident'"
            }
        },
        "time_limit": 60,
        "damage_rate": 35
    },
    "man_in_middle": {
        "name": "🔀 Man-in-the-Middle",
        "severity": "Crítica",
        "description": "Atacante interceptando comunicaciones entre ATMs y core banking",
        "indicators": [
            "Certificado SSL no reconocido en conexiones ATM",
            "ARP spoofing detectado en segmento de red ATM",
            "Transacciones duplicadas con montos alterados",
            "MAC address 00:11:22:33:44:55 no registrado"
        ],
        "target_system": "atm_network",
        "solutions": {
            "correct": ["enable_arp_inspection", "force_cert_pinning", "isolate_segment", "trace_attacker"],
            "commands": {
                "enable_arp_inspection": "switch --enable-dai --vlan atm-network",
                "force_cert_pinning": "atm-config --cert-pinning strict --reject-invalid",
                "isolate_segment": "network --isolate vlan-atm --emergency",
                "trace_attacker": "tcpdump -i eth0 -w capture.pcap && wireshark analyze"
            }
        },
        "time_limit": 90,
        "damage_rate": 55
    },
    "social_engineering": {
        "name": "🎭 Ingeniería Social (Vishing)",
        "severity": "Media",
        "description": "Atacante llamando haciéndose pasar por soporte técnico de Microsoft",
        "indicators": [
            "5 empleados reportan llamada de 'Microsoft Security'",
            "Solicitan instalar 'TeamViewer' para 'limpiar virus'",
            "1 empleado confirma haber dado acceso remoto",
            "Número de origen: +1-800-FAKE-NUM (spoofed)"
        ],
        "target_system": "hr_system",
        "solutions": {
            "correct": ["disconnect_endpoint", "scan_system", "awareness_alert", "block_remote_tools"],
            "commands": {
                "disconnect_endpoint": "network --disconnect --hostname victim-pc-01",
                "scan_system": "edr --full-scan --hostname victim-pc-01",
                "awareness_alert": "notify --all-staff --template vishing-alert",
                "block_remote_tools": "gpo --block-apps teamviewer,anydesk,logmein"
            }
        },
        "time_limit": 120,
        "damage_rate": 15
    },
    "data_exfiltration": {
        "name": "📤 Exfiltración de Datos",
        "severity": "Crítica",
        "description": "Transferencia masiva de datos hacia servidor externo",
        "indicators": [
            "100GB transferidos a IP 45.33.32.156 (conocido malicioso)",
            "Protocolo: DNS tunneling (queries TXT sospechosas)",
            "Datos: base de datos de pacientes con PII/PHI",
            "Origen: servidor de historiales médicos"
        ],
        "target_system": "medical_records",
        "solutions": {
            "correct": ["block_dns_tunnel", "isolate_server", "legal_notification", "forensic_analysis"],
            "commands": {
                "block_dns_tunnel": "dns --block-txt-queries --log --alert",
                "isolate_server": "network --isolate medical-records-srv --preserve",
                "legal_notification": "incident --notify-legal --hipaa-breach --timeline 72h",
                "forensic_analysis": "forensics --full-capture --chain-of-custody"
            }
        },
        "time_limit": 60,
        "damage_rate": 65
    },
    "supply_chain": {
        "name": "📦 Ataque Supply Chain",
        "severity": "Crítica",
        "description": "Actualización de software legítimo comprometida con malware",
        "indicators": [
            "Actualización de SolarWinds con hash no coincidente",
            "Backdoor detectado en DLL: OrionImprovementBusinessLayer",
            "500 servidores ejecutan versión comprometida",
            "C2 encubierto en DNS: avsvmcloud.com"
        ],
        "target_system": "backup_center",
        "solutions": {
            "correct": ["rollback_update", "block_c2_dns", "audit_all_systems", "vendor_coordination"],
            "commands": {
                "rollback_update": "patch --rollback --product solarwinds --version last-known-good",
                "block_c2_dns": "dns --sinkhole avsvmcloud.com --all-resolvers",
                "audit_all_systems": "inventory --scan-all --check-hashes --report",
                "vendor_coordination": "ticket --vendor solarwinds --severity critical"
            }
        },
        "time_limit": 240,
        "damage_rate": 70
    },
    "dns_hijacking": {
        "name": "🌐 DNS Hijacking",
        "severity": "Alta",
        "description": "Registros DNS modificados para redirigir tráfico",
        "indicators": [
            "portal.gobierno.com resuelve a IP no autorizada",
            "Certificado SSL inválido en portal oficial",
            "Usuarios reportan página de login diferente",
            "NS records modificados sin autorización"
        ],
        "target_system": "citizen_portal",
        "solutions": {
            "correct": ["restore_dns", "enable_dnssec", "notify_registrar", "user_warning"],
            "commands": {
                "restore_dns": "dns --restore-from-backup --zone gobierno.com",
                "enable_dnssec": "dnssec --enable --zone gobierno.com --sign",
                "notify_registrar": "registrar --contact --report-hijack --emergency",
                "user_warning": "notify --public --message 'no-ingresar-credenciales'"
            }
        },
        "time_limit": 90,
        "damage_rate": 40
    },
    "watering_hole": {
        "name": "💧 Watering Hole Attack",
        "severity": "Alta",
        "description": "Sitio web frecuentado por empleados comprometido con exploit",
        "indicators": [
            "Sitio sectorial www.gov-news-portal.com infectado",
            "Exploit kit: Angler detectado en iframe oculto",
            "12 endpoints infectados tras visitar el sitio",
            "CVE-2024-5678 (Chrome 0-day) utilizado"
        ],
        "target_system": "internal_comms",
        "solutions": {
            "correct": ["block_site", "patch_browsers", "scan_infected", "threat_intel_share"],
            "commands": {
                "block_site": "proxy --block-url gov-news-portal.com --category malware",
                "patch_browsers": "wsus --deploy-update chrome --emergency",
                "scan_infected": "edr --scan --targets visited_users.txt",
                "threat_intel_share": "intel --share --isac government --iocs watering_hole.json"
            }
        },
        "time_limit": 150,
        "damage_rate": 30
    },
    "credential_theft": {
        "name": "🔓 Robo de Credenciales",
        "severity": "Alta",
        "description": "Keylogger detectado capturando credenciales de desarrolladores",
        "indicators": [
            "Proceso sospechoso: keylog.exe en 3 estaciones dev",
            "Exfiltración de datos a pastebin.com detectada",
            "Credenciales de GitHub/AWS potencialmente comprometidas",
            "Conexión persistente a 192.99.xxx.xxx"
        ],
        "target_system": "dev_servers",
        "solutions": {
            "correct": ["kill_keylogger", "rotate_all_secrets", "audit_repositories", "enforce_hardware_keys"],
            "commands": {
                "kill_keylogger": "edr --kill-process keylog.exe --cleanup",
                "rotate_all_secrets": "vault --rotate-all --scope dev-team --notify",
                "audit_repositories": "git --audit-commits --last 30d --check-secrets",
                "enforce_hardware_keys": "auth --require-yubikey --group developers"
            }
        },
        "time_limit": 120,
        "damage_rate": 35
    }
}

# Acciones disponibles organizadas por categoría
AVAILABLE_ACTIONS = {
    "red": {
        "name": "🌐 Red",
        "actions": {
            "block_ip": {
                "name": "Bloquear IP",
                "command": "iptables -A INPUT -s {ip} -j DROP",
                "description": "Bloquea una IP específica en el firewall"
            },
            "isolate_network": {
                "name": "Aislar Segmento",
                "command": "network --isolate --segment {segment}",
                "description": "Aísla completamente un segmento de red"
            },
            "rate_limiting": {
                "name": "Limitar Tráfico",
                "command": "nginx --rate-limit {rate}r/s",
                "description": "Aplica límites de velocidad al tráfico"
            },
            "geo_blocking": {
                "name": "Bloqueo Geográfico",
                "command": "firewall --geo-block {countries}",
                "description": "Bloquea tráfico de países específicos"
            }
        }
    },
    "endpoint": {
        "name": "💻 Endpoint",
        "actions": {
            "kill_process": {
                "name": "Terminar Proceso",
                "command": "taskkill /F /IM {process}",
                "description": "Termina un proceso malicioso"
            },
            "quarantine": {
                "name": "Cuarentena",
                "command": "edr --quarantine --hostname {host}",
                "description": "Pone un endpoint en cuarentena"
            },
            "full_scan": {
                "name": "Escaneo Completo",
                "command": "av --full-scan --target {target}",
                "description": "Ejecuta escaneo antivirus completo"
            },
            "disable_user": {
                "name": "Deshabilitar Usuario",
                "command": "ad --disable-user {user}",
                "description": "Deshabilita cuenta de usuario en AD"
            }
        }
    },
    "identidad": {
        "name": "🔐 Identidad",
        "actions": {
            "reset_password": {
                "name": "Resetear Contraseña",
                "command": "ad --force-reset --user {user}",
                "description": "Fuerza reset de contraseña"
            },
            "enable_mfa": {
                "name": "Activar MFA",
                "command": "auth --require-mfa --scope {scope}",
                "description": "Activa autenticación multifactor"
            },
            "revoke_sessions": {
                "name": "Revocar Sesiones",
                "command": "auth --revoke-all --user {user}",
                "description": "Revoca todas las sesiones activas"
            },
            "lockout_account": {
                "name": "Bloquear Cuenta",
                "command": "ad --lockout --user {user} --duration {time}",
                "description": "Bloquea cuenta temporalmente"
            }
        }
    },
    "forense": {
        "name": "🔍 Forense",
        "actions": {
            "capture_memory": {
                "name": "Capturar Memoria",
                "command": "forensics --memory-dump --target {target}",
                "description": "Captura memoria RAM para análisis"
            },
            "collect_logs": {
                "name": "Recolectar Logs",
                "command": "forensics --collect-logs --timeframe {time}",
                "description": "Recolecta logs para investigación"
            },
            "preserve_evidence": {
                "name": "Preservar Evidencia",
                "command": "forensics --preserve --legal-hold",
                "description": "Preserva evidencia con cadena de custodia"
            },
            "timeline_analysis": {
                "name": "Análisis Timeline",
                "command": "forensics --timeline --target {target}",
                "description": "Genera timeline de eventos"
            }
        }
    },
    "comunicacion": {
        "name": "📢 Comunicación",
        "actions": {
            "alert_team": {
                "name": "Alertar Equipo",
                "command": "notify --team soc --priority {priority}",
                "description": "Envía alerta al equipo SOC"
            },
            "notify_management": {
                "name": "Notificar Gerencia",
                "command": "notify --management --incident {id}",
                "description": "Escala incidente a gerencia"
            },
            "user_awareness": {
                "name": "Alerta Usuarios",
                "command": "notify --all-staff --template {template}",
                "description": "Envía alerta de seguridad a usuarios"
            },
            "vendor_contact": {
                "name": "Contactar Vendor",
                "command": "ticket --vendor {vendor} --priority critical",
                "description": "Abre ticket con proveedor"
            }
        }
    },
    "mitigacion": {
        "name": "🛡️ Mitigación",
        "actions": {
            "enable_waf": {
                "name": "Activar WAF",
                "command": "waf --enable --ruleset {ruleset}",
                "description": "Activa reglas de Web Application Firewall"
            },
            "backup_restore": {
                "name": "Restaurar Backup",
                "command": "backup --restore --point {point}",
                "description": "Restaura desde punto de backup"
            },
            "patch_emergency": {
                "name": "Parche Emergencia",
                "command": "patch --deploy --emergency --target {target}",
                "description": "Despliega parche de emergencia"
            },
            "block_domain": {
                "name": "Bloquear Dominio",
                "command": "dns --sinkhole {domain}",
                "description": "Bloquea dominio malicioso"
            }
        }
    }
}

# Logros/Achievements
ACHIEVEMENTS = {
    "first_blood": {"name": "🩸 First Blood", "desc": "Completa tu primer escenario", "xp": 100},
    "speed_demon": {"name": "⚡ Speed Demon", "desc": "Mitiga un ataque en menos de 30 segundos", "xp": 250},
    "perfect_defense": {"name": "🏆 Defensa Perfecta", "desc": "Completa sin recibir daño", "xp": 500},
    "command_master": {"name": "💻 Command Master", "desc": "Usa 10 comandos diferentes", "xp": 200},
    "scenario_clear": {"name": "🎯 Scenario Clear", "desc": "Completa los 4 escenarios", "xp": 1000},
    "ransomware_killer": {"name": "🔐 Ransomware Killer", "desc": "Detén 3 ataques de ransomware", "xp": 300},
    "no_downtime": {"name": "⏰ Zero Downtime", "desc": "Mantén 100% uptime en una misión", "xp": 400}
}

# ============================================
# INICIALIZACIÓN DEL ESTADO DEL JUEGO
# ============================================

def init_game_state():
    if 'game_started' not in st.session_state:
        st.session_state.game_started = False
    if 'current_screen' not in st.session_state:
        st.session_state.current_screen = 'menu'
    if 'selected_scenario' not in st.session_state:
        st.session_state.selected_scenario = None
    if 'player_stats' not in st.session_state:
        st.session_state.player_stats = {
            'name': 'Analista',
            'level': 1,
            'xp': 0,
            'xp_to_next': 500,
            'total_score': 0,
            'missions_completed': 0,
            'attacks_mitigated': 0,
            'perfect_defenses': 0,
            'achievements': [],
            'commands_used': set()
        }
    if 'current_attack' not in st.session_state:
        st.session_state.current_attack = None
    if 'attack_active' not in st.session_state:
        st.session_state.attack_active = False
    if 'system_health' not in st.session_state:
        st.session_state.system_health = 100
    if 'time_remaining' not in st.session_state:
        st.session_state.time_remaining = 0
    if 'attack_start_time' not in st.session_state:
        st.session_state.attack_start_time = None
    if 'actions_taken' not in st.session_state:
        st.session_state.actions_taken = []
    if 'game_logs' not in st.session_state:
        st.session_state.game_logs = []
    if 'systems_status' not in st.session_state:
        st.session_state.systems_status = {}
    if 'mission_result' not in st.session_state:
        st.session_state.mission_result = None
    if 'tutorial_completed' not in st.session_state:
        st.session_state.tutorial_completed = False

init_game_state()

# ============================================
# FUNCIONES AUXILIARES
# ============================================

def add_xp(amount):
    """Añade XP y verifica subida de nivel"""
    st.session_state.player_stats['xp'] += amount
    while st.session_state.player_stats['xp'] >= st.session_state.player_stats['xp_to_next']:
        st.session_state.player_stats['xp'] -= st.session_state.player_stats['xp_to_next']
        st.session_state.player_stats['level'] += 1
        st.session_state.player_stats['xp_to_next'] = int(st.session_state.player_stats['xp_to_next'] * 1.5)
        add_log("🎉 ¡SUBISTE DE NIVEL!", "success")

def add_log(message, log_type="info"):
    """Añade entrada al log del juego"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.game_logs.append({
        'time': timestamp,
        'message': message,
        'type': log_type
    })
    # Mantener solo los últimos 50 logs
    if len(st.session_state.game_logs) > 50:
        st.session_state.game_logs = st.session_state.game_logs[-50:]

def unlock_achievement(achievement_id):
    """Desbloquea un logro"""
    if achievement_id not in st.session_state.player_stats['achievements']:
        achievement = ACHIEVEMENTS[achievement_id]
        st.session_state.player_stats['achievements'].append(achievement_id)
        add_xp(achievement['xp'])
        add_log(f"🏆 ¡LOGRO DESBLOQUEADO: {achievement['name']}!", "success")

def calculate_score(time_taken, health_remaining, perfect):
    """Calcula la puntuación de la misión"""
    base_score = 1000
    time_bonus = max(0, (300 - time_taken) * 2)
    health_bonus = health_remaining * 5
    perfect_bonus = 500 if perfect else 0
    
    total = base_score + time_bonus + health_bonus + perfect_bonus
    return int(total)

def get_severity_color(severity):
    """Retorna el color según la severidad"""
    colors = {
        "Crítica": "#ff0000",
        "Alta": "#ff8800",
        "Media": "#ffff00",
        "Baja": "#00ff00"
    }
    return colors.get(severity, "#ffffff")

# ============================================
# PANTALLA DE MENÚ PRINCIPAL
# ============================================

def render_main_menu():
    # Título principal con efecto
    st.markdown("""
    <div style="text-align: center; padding: 30px 0;">
        <div class="main-title">🛡️ SOC DEFENDER 3D</div>
        <div class="subtitle">Simulador de Centro de Operaciones de Seguridad</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats del jugador en la parte superior
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🎖️ Nivel", st.session_state.player_stats['level'])
    with col2:
        st.metric("⭐ XP", f"{st.session_state.player_stats['xp']}/{st.session_state.player_stats['xp_to_next']}")
    with col3:
        st.metric("🎯 Misiones", st.session_state.player_stats['missions_completed'])
    with col4:
        st.metric("🏆 Logros", len(st.session_state.player_stats['achievements']))
    
    st.markdown("---")
    
    # Botón de tutorial si no se ha completado
    if not st.session_state.tutorial_completed:
        st.markdown("""
        <div class="card-3d" style="background: linear-gradient(145deg, #1a3a1a, #0d200d); border-color: #00ff00;">
            <h3 style="color: #00ff00;">📚 ¿Primera vez jugando?</h3>
            <p>Completa el tutorial para aprender los controles y mecánicas del juego.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("▶️ INICIAR TUTORIAL", key="tutorial_btn", use_container_width=True):
            st.session_state.current_screen = 'tutorial'
            st.rerun()
        st.markdown("---")
    
    # Selección de escenario
    st.markdown("""
    <h2 style="text-align: center; color: #00ffff; margin-bottom: 30px;">
        🎮 SELECCIONA TU ESCENARIO
    </h2>
    """, unsafe_allow_html=True)
    
    # Grid de escenarios
    col1, col2 = st.columns(2)
    
    with col1:
        # Banco
        st.markdown(f"""
        <div class="scenario-card scenario-bank">
            <div class="scenario-icon" style="color: #00ff88;">🏦</div>
            <div class="scenario-title" style="color: #00ff88;">Banco Nacional SecureBank</div>
            <div class="scenario-desc">Sistema financiero con millones en transacciones diarias</div>
            <div style="margin-top: 15px; text-align: center;">
                <span style="background: #00ff88; color: #000; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">
                    ⚔️ Dificultad: Difícil
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🎮 JUGAR BANCO", key="play_bank", use_container_width=True):
            st.session_state.selected_scenario = 'bank'
            st.session_state.current_screen = 'mission_briefing'
            st.rerun()
        
        # Gobierno
        st.markdown(f"""
        <div class="scenario-card scenario-gov">
            <div class="scenario-icon" style="color: #4488ff;">🏛️</div>
            <div class="scenario-title" style="color: #4488ff;">Centro de Datos Gubernamental</div>
            <div class="scenario-desc">Infraestructura crítica nacional clasificada</div>
            <div style="margin-top: 15px; text-align: center;">
                <span style="background: #4488ff; color: #000; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">
                    💀 Dificultad: Extremo
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🎮 JUGAR GOBIERNO", key="play_gov", use_container_width=True):
            st.session_state.selected_scenario = 'government'
            st.session_state.current_screen = 'mission_briefing'
            st.rerun()
    
    with col2:
        # Hospital
        st.markdown(f"""
        <div class="scenario-card scenario-hospital">
            <div class="scenario-icon" style="color: #ff4444;">🏥</div>
            <div class="scenario-title" style="color: #ff4444;">Hospital Central de Emergencias</div>
            <div class="scenario-desc">Centro médico con sistemas de vida críticos</div>
            <div style="margin-top: 15px; text-align: center;">
                <span style="background: #ff4444; color: #fff; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">
                    ☠️ Dificultad: Crítico
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🎮 JUGAR HOSPITAL", key="play_hospital", use_container_width=True):
            st.session_state.selected_scenario = 'hospital'
            st.session_state.current_screen = 'mission_briefing'
            st.rerun()
        
        # Empresa
        st.markdown(f"""
        <div class="scenario-card scenario-empresa">
            <div class="scenario-icon" style="color: #ff8800;">🏢</div>
            <div class="scenario-title" style="color: #ff8800;">TechCorp International</div>
            <div class="scenario-desc">Empresa tecnológica con propiedad intelectual valiosa</div>
            <div style="margin-top: 15px; text-align: center;">
                <span style="background: #ff8800; color: #000; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">
                    ⚡ Dificultad: Medio
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🎮 JUGAR EMPRESA", key="play_enterprise", use_container_width=True):
            st.session_state.selected_scenario = 'enterprise'
            st.session_state.current_screen = 'mission_briefing'
            st.rerun()
    
    # Logros desbloqueados
    if st.session_state.player_stats['achievements']:
        st.markdown("---")
        st.markdown("### 🏆 Logros Desbloqueados")
        cols = st.columns(4)
        for i, ach_id in enumerate(st.session_state.player_stats['achievements']):
            with cols[i % 4]:
                ach = ACHIEVEMENTS[ach_id]
                st.markdown(f"""
                <div style="background: rgba(255,215,0,0.1); border: 1px solid gold; border-radius: 10px; padding: 10px; text-align: center; margin: 5px 0;">
                    <div style="font-size: 1.5rem;">{ach['name'].split()[0]}</div>
                    <div style="font-size: 0.8rem; color: gold;">{ach['name'].split(' ', 1)[1] if ' ' in ach['name'] else ''}</div>
                </div>
                """, unsafe_allow_html=True)

# ============================================
# PANTALLA DE TUTORIAL
# ============================================

def render_tutorial():
    st.markdown("""
    <div class="card-3d">
        <h1 style="color: #00ffff; text-align: center;">📚 TUTORIAL - SOC DEFENDER</h1>
    </div>
    """, unsafe_allow_html=True)
    
    tabs = st.tabs(["🎮 Básico", "⌨️ Comandos", "🎯 Estrategia", "🏆 Puntuación"])
    
    with tabs[0]:
        st.markdown("""
        ### 🎯 Objetivo del Juego
        
        Eres un **Analista de Seguridad** en un Centro de Operaciones de Seguridad (SOC). 
        Tu misión es **defender** la infraestructura de diferentes organizaciones contra ciberataques.
        
        ### 🎮 Cómo Jugar
        
        1. **Selecciona un escenario** (Banco, Hospital, Gobierno, Empresa)
        2. **Lee el briefing** para entender la infraestructura
        3. **Cuando comience el ataque**, verás indicadores de compromiso (IOCs)
        4. **Usa los botones de acción** o escribe comandos para defender
        5. **Mitiga el ataque** antes de que el sistema pierda toda su salud
        
        ### ❤️ Sistema de Salud
        
        - Comienzas con **100% de salud** del sistema
        - Cada segundo que pasa **sin defender**, el ataque causa daño
        - Si llega a **0%**, pierdes la misión
        - Acciones correctas **detienen el daño** y pueden restaurar salud
        """)
    
    with tabs[1]:
        st.markdown("""
        ### ⌨️ Comandos Disponibles
        
        Puedes usar los **botones de acción rápida** o escribir comandos en la terminal:
        """)
        
        for category, data in AVAILABLE_ACTIONS.items():
            with st.expander(f"{data['name']}", expanded=False):
                for action_id, action in data['actions'].items():
                    st.markdown(f"""
                    <div class="command-item">
                        <div class="command-syntax">{action['command']}</div>
                        <div class="command-desc">{action['description']}</div>
                    </div>
                    """, unsafe_allow_html=True)
    
    with tabs[2]:
        st.markdown("""
        ### 🧠 Estrategias de Defensa
        
        **1. Lee los indicadores de compromiso (IOCs)**
        - Te dicen exactamente qué está pasando
        - Pistas sobre qué tipo de ataque es
        
        **2. Prioriza acciones críticas**
        - Primero: **Contener** (aislar sistemas afectados)
        - Segundo: **Eliminar** (matar procesos, bloquear IPs)
        - Tercero: **Recuperar** (restaurar backups, resetear credenciales)
        
        **3. No entres en pánico**
        - Lee bien antes de actuar
        - Acciones incorrectas pueden empeorar la situación
        
        **4. Aprende de cada ataque**
        - Cada tipo de ataque tiene soluciones específicas
        - La experiencia te hará más rápido
        """)
    
    with tabs[3]:
        st.markdown("""
        ### 🏆 Sistema de Puntuación
        
        Tu puntuación se calcula así:
        
        | Componente | Puntos |
        |------------|--------|
        | Base por completar | 1,000 |
        | Bonus por tiempo | (300 - segundos) × 2 |
        | Bonus por salud | salud_restante × 5 |
        | Defensa perfecta | +500 |
        
        ### ⭐ Experiencia (XP)
        
        - Ganas XP por completar misiones
        - Desbloquear logros da XP bonus
        - Sube de nivel para demostrar tu experiencia
        
        ### 🏅 Logros
        
        Completa desafíos especiales para desbloquear logros:
        - **First Blood**: Completa tu primera misión
        - **Speed Demon**: Mitiga en menos de 30 segundos
        - **Defensa Perfecta**: Sin recibir daño
        - ¡Y muchos más!
        """)
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ VOLVER AL MENÚ", use_container_width=True):
            st.session_state.current_screen = 'menu'
            st.rerun()
    with col2:
        if st.button("✅ TUTORIAL COMPLETADO", use_container_width=True, type="primary"):
            st.session_state.tutorial_completed = True
            st.session_state.current_screen = 'menu'
            add_xp(50)
            st.rerun()

# ============================================
# PANTALLA DE BRIEFING DE MISIÓN
# ============================================

def render_mission_briefing():
    scenario = SCENARIOS[st.session_state.selected_scenario]
    
    st.markdown(f"""
    <div class="card-3d" style="border-color: {scenario['color']};">
        <h1 style="color: {scenario['color']}; text-align: center;">📋 BRIEFING DE MISIÓN</h1>
        <h2 style="text-align: center; opacity: 0.8;">{scenario['name']}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <div class="card-3d">
            <h3 style="color: #00ffff;">📝 Descripción del Escenario</h3>
            <p style="font-size: 1.1rem; line-height: 1.8;">{scenario['description']}</p>
            <p style="margin-top: 20px;">
                <strong style="color: {scenario['color']};">Dificultad:</strong> {scenario['difficulty']}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sistemas de la infraestructura
        st.markdown("""
        <div class="card-3d">
            <h3 style="color: #00ffff;">🖥️ Infraestructura a Defender</h3>
        </div>
        """, unsafe_allow_html=True)
        
        cols = st.columns(3)
        for i, (sys_id, sys_info) in enumerate(scenario['systems'].items()):
            with cols[i % 3]:
                critical_badge = "🔴 CRÍTICO" if sys_info['critical'] else "🟢 Normal"
                st.markdown(f"""
                <div class="server-node">
                    <div class="server-icon">{sys_info['icon']}</div>
                    <div class="server-name" style="color: #00ffff;">{sys_info['name']}</div>
                    <span class="server-status {'status-critical' if sys_info['critical'] else 'status-online'}">{critical_badge}</span>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="card-3d">
            <h3 style="color: #ff8800;">⚠️ Amenazas Posibles</h3>
        </div>
        """, unsafe_allow_html=True)
        
        for attack_id in scenario['attacks']:
            if attack_id in ATTACKS:
                attack = ATTACKS[attack_id]
                st.markdown(f"""
                <div style="background: rgba(255, 0, 0, 0.1); border-left: 3px solid {get_severity_color(attack['severity'])}; padding: 10px; margin: 10px 0; border-radius: 5px;">
                    <strong style="color: {get_severity_color(attack['severity'])};">{attack['name']}</strong>
                    <div style="font-size: 0.8rem; color: #888;">Severidad: {attack['severity']}</div>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="card-3d" style="margin-top: 20px;">
            <h3 style="color: #00ff88;">🎯 Objetivos</h3>
            <ul style="color: #aaa;">
                <li>Detectar el ataque entrante</li>
                <li>Identificar sistemas afectados</li>
                <li>Ejecutar acciones de contención</li>
                <li>Mitigar la amenaza</li>
                <li>Mantener sistemas operativos</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ VOLVER", use_container_width=True):
            st.session_state.current_screen = 'menu'
            st.rerun()
    with col2:
        if st.button("🚀 INICIAR MISIÓN", use_container_width=True, type="primary"):
            # Inicializar la misión
            st.session_state.current_screen = 'mission'
            st.session_state.system_health = 100
            st.session_state.actions_taken = []
            st.session_state.game_logs = []
            st.session_state.mission_result = None
            
            # Seleccionar ataque aleatorio para este escenario
            available_attacks = scenario['attacks']
            attack_id = random.choice(available_attacks)
            st.session_state.current_attack = ATTACKS[attack_id]
            st.session_state.current_attack['id'] = attack_id
            st.session_state.attack_active = True
            st.session_state.attack_start_time = time.time()
            st.session_state.time_remaining = st.session_state.current_attack['time_limit']
            
            # Inicializar estado de sistemas
            st.session_state.systems_status = {sys_id: 'online' for sys_id in scenario['systems'].keys()}
            target = st.session_state.current_attack.get('target_system')
            if target in st.session_state.systems_status:
                st.session_state.systems_status[target] = 'under_attack'
            
            add_log("🚨 ¡ALERTA DE SEGURIDAD DETECTADA!", "error")
            add_log(f"Tipo de amenaza: {st.session_state.current_attack['name']}", "warning")
            
            st.rerun()
    with col3:
        pass

# ============================================
# PANTALLA PRINCIPAL DE MISIÓN (GAMEPLAY)
# ============================================

def render_mission():
    scenario = SCENARIOS[st.session_state.selected_scenario]
    attack = st.session_state.current_attack
    
    # Verificar si la misión terminó
    if st.session_state.mission_result:
        render_mission_result()
        return
    
    # Header con stats del juego
    st.markdown(f"""
    <div style="display: flex; justify-content: space-between; align-items: center; padding: 10px 20px; background: rgba(0,0,0,0.5); border-radius: 15px; margin-bottom: 20px; border: 1px solid {scenario['color']};">
        <div>
            <span style="color: {scenario['color']}; font-size: 1.2rem; font-weight: bold;">{scenario['name']}</span>
        </div>
        <div style="display: flex; gap: 30px;">
            <div style="text-align: center;">
                <div style="color: #888; font-size: 0.8rem;">SALUD SISTEMA</div>
                <div style="color: {'#00ff88' if st.session_state.system_health > 50 else '#ff8800' if st.session_state.system_health > 25 else '#ff0000'}; font-size: 1.5rem; font-weight: bold;">
                    {st.session_state.system_health}%
                </div>
            </div>
            <div style="text-align: center;">
                <div style="color: #888; font-size: 0.8rem;">TIEMPO</div>
                <div style="color: #00ffff; font-size: 1.5rem; font-weight: bold;">
                    {st.session_state.time_remaining}s
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Barra de salud visual
    health_color = '#00ff88' if st.session_state.system_health > 50 else '#ff8800' if st.session_state.system_health > 25 else '#ff0000'
    st.markdown(f"""
    <div class="progress-gaming">
        <div class="progress-fill" style="width: {st.session_state.system_health}%; background: linear-gradient(90deg, {health_color}, {health_color}aa);"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Layout principal
    col_main, col_side = st.columns([2, 1])
    
    with col_main:
        # Panel de ataque activo
        if st.session_state.attack_active:
            st.markdown(f"""
            <div class="attack-panel">
                <h2 style="color: #ff0000; text-align: center; margin-top: 15px;">
                    {attack['name']}
                </h2>
                <p style="text-align: center; color: #ffaaaa;">{attack['description']}</p>
                
                <h4 style="color: #ff8800; margin-top: 20px;">📊 Indicadores de Compromiso (IOCs):</h4>
            </div>
            """, unsafe_allow_html=True)
            
            for indicator in attack['indicators']:
                st.markdown(f"""
                <div style="background: rgba(255,0,0,0.1); border-left: 3px solid #ff4444; padding: 10px; margin: 5px 0; font-family: monospace; color: #ff8888;">
                    ⚠️ {indicator}
                </div>
                """, unsafe_allow_html=True)
        
        # Infraestructura visual
        st.markdown("""
        <div class="card-3d" style="margin-top: 20px;">
            <h3 style="color: #00ffff;">🖥️ Estado de la Infraestructura</h3>
        </div>
        """, unsafe_allow_html=True)
        
        cols = st.columns(3)
        for i, (sys_id, sys_info) in enumerate(scenario['systems'].items()):
            with cols[i % 3]:
                status = st.session_state.systems_status.get(sys_id, 'online')
                status_class = 'under-attack' if status == 'under_attack' else 'protected' if status == 'protected' else ''
                status_badge_class = 'status-critical' if status == 'under_attack' else 'status-online' if status == 'protected' else 'status-online'
                status_text = '🔴 ATACADO' if status == 'under_attack' else '🟢 PROTEGIDO' if status == 'protected' else '🟢 ONLINE'
                
                st.markdown(f"""
                <div class="server-node {status_class}">
                    <div class="server-icon">{sys_info['icon']}</div>
                    <div class="server-name">{sys_info['name']}</div>
                    <span class="server-status {status_badge_class}">{status_text}</span>
                </div>
                """, unsafe_allow_html=True)
        
        # Panel de acciones
        st.markdown("""
        <div class="card-3d" style="margin-top: 20px;">
            <h3 style="color: #00ffff;">🎮 PANEL DE ACCIONES</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Tabs de categorías de acciones
        action_tabs = st.tabs(["🌐 Red", "💻 Endpoint", "🔐 Identidad", "🔍 Forense", "📢 Comunicación", "🛡️ Mitigación"])
        
        categories = list(AVAILABLE_ACTIONS.keys())
        for tab_idx, tab in enumerate(action_tabs):
            with tab:
                category = categories[tab_idx]
                cat_data = AVAILABLE_ACTIONS[category]
                
                cols = st.columns(2)
                for i, (action_id, action) in enumerate(cat_data['actions'].items()):
                    with cols[i % 2]:
                        # Determinar si esta acción es correcta para el ataque actual
                        correct_actions = attack['solutions']['correct']
                        is_correct = action_id in correct_actions
                        
                        if st.button(f"{action['name']}", key=f"action_{category}_{action_id}", use_container_width=True):
                            execute_action(action_id, action, is_correct)
                            st.rerun()
        
        # Terminal de comandos
        st.markdown("""
        <div class="terminal-3d" style="margin-top: 20px;">
            <div class="terminal-header">root@soc-defender:~# Terminal de Comandos</div>
        </div>
        """, unsafe_allow_html=True)
        
        command_input = st.text_input(
            "Escribe un comando:",
            placeholder="Ejemplo: iptables -A INPUT -s 192.168.1.1 -j DROP",
            key="command_input",
            label_visibility="collapsed"
        )
        
        col_exec, col_guide = st.columns([1, 1])
        with col_exec:
            if st.button("▶️ EJECUTAR COMANDO", use_container_width=True, type="primary"):
                if command_input:
                    process_command(command_input)
                    st.rerun()
        with col_guide:
            with st.expander("📖 GUÍA DE COMANDOS"):
                st.markdown("**Comandos sugeridos para este ataque:**")
                for solution_id in attack['solutions']['correct']:
                    if solution_id in attack['solutions']['commands']:
                        cmd = attack['solutions']['commands'][solution_id]
                        st.code(cmd, language="bash")
    
    with col_side:
        # Log en tiempo real
        st.markdown("""
        <div class="card-3d">
            <h4 style="color: #00ffff;">📜 LOG EN TIEMPO REAL</h4>
        </div>
        """, unsafe_allow_html=True)
        
        log_container = st.container()
        with log_container:
            st.markdown('<div class="live-log">', unsafe_allow_html=True)
            for log in reversed(st.session_state.game_logs[-15:]):
                log_class = f"log-{log['type']}"
                st.markdown(f"""
                <div class="log-entry">
                    <span class="log-time">[{log['time']}]</span>
                    <span class="{log_class}">{log['message']}</span>
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Acciones tomadas
        st.markdown("""
        <div class="card-3d" style="margin-top: 20px;">
            <h4 style="color: #00ffff;">✅ Acciones Ejecutadas</h4>
        </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.actions_taken:
            for action in st.session_state.actions_taken[-5:]:
                color = '#00ff88' if action['correct'] else '#ff4444'
                icon = '✓' if action['correct'] else '✗'
                st.markdown(f"""
                <div style="border-left: 3px solid {color}; padding: 5px 10px; margin: 5px 0; font-size: 0.85rem;">
                    <span style="color: {color};">{icon}</span> {action['name']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("<p style='color: #666; font-size: 0.9rem;'>Ninguna acción ejecutada aún...</p>", unsafe_allow_html=True)
        
        # Botón de emergencia
        st.markdown("---")
        if st.button("🚨 ABANDONAR MISIÓN", use_container_width=True, type="secondary"):
            st.session_state.mission_result = 'abandoned'
            st.rerun()
    
    # Auto-actualización del juego (simulación de tiempo)
    if st.session_state.attack_active:
        # Calcular daño basado en tiempo
        if st.session_state.time_remaining > 0:
            st.session_state.time_remaining -= 1
            
            # Aplicar daño si no se han tomado acciones correctas
            correct_actions_taken = sum(1 for a in st.session_state.actions_taken if a['correct'])
            if correct_actions_taken < 2:  # Se necesitan al menos 2 acciones correctas para detener el daño
                damage = attack['damage_rate'] / 10
                st.session_state.system_health = max(0, st.session_state.system_health - damage)
            
            # Verificar condiciones de fin de juego
            if st.session_state.system_health <= 0:
                st.session_state.mission_result = 'defeat'
                st.session_state.attack_active = False
            elif st.session_state.time_remaining <= 0:
                if st.session_state.system_health > 50:
                    st.session_state.mission_result = 'victory'
                else:
                    st.session_state.mission_result = 'partial'
                st.session_state.attack_active = False
            elif correct_actions_taken >= 3:  # Victoria por acciones correctas
                st.session_state.mission_result = 'victory'
                st.session_state.attack_active = False
                add_log("🎉 ¡ATAQUE NEUTRALIZADO CON ÉXITO!", "success")
        
        # Auto-refresh para simular tiempo real
        time.sleep(0.1)
        st.rerun()

def execute_action(action_id, action, is_correct):
    """Ejecuta una acción y actualiza el estado del juego"""
    st.session_state.actions_taken.append({
        'name': action['name'],
        'command': action['command'],
        'correct': is_correct,
        'time': datetime.now().strftime("%H:%M:%S")
    })
    
    if is_correct:
        add_log(f"✅ {action['name']} - ¡ACCIÓN EFECTIVA!", "success")
        # Restaurar algo de salud por acción correcta
        st.session_state.system_health = min(100, st.session_state.system_health + 10)
        
        # Marcar sistema como protegido si es el objetivo
        target = st.session_state.current_attack.get('target_system')
        if target in st.session_state.systems_status:
            st.session_state.systems_status[target] = 'protected'
        
        # Añadir comando a la lista de usados
        st.session_state.player_stats['commands_used'].add(action_id)
        
        # Verificar logro de comandos
        if len(st.session_state.player_stats['commands_used']) >= 10:
            unlock_achievement('command_master')
    else:
        add_log(f"❌ {action['name']} - Acción no óptima para este ataque", "warning")
        # Pequeña penalización por acción incorrecta
        st.session_state.system_health = max(0, st.session_state.system_health - 2)

def process_command(command):
    """Procesa un comando escrito manualmente"""
    attack = st.session_state.current_attack
    command_lower = command.lower()
    
    # Verificar si el comando coincide con alguna solución correcta
    is_correct = False
    for solution_id, solution_cmd in attack['solutions']['commands'].items():
        # Verificar coincidencia parcial del comando
        key_parts = solution_cmd.lower().split()[:2]  # Primeras 2 partes del comando
        if all(part in command_lower for part in key_parts):
            is_correct = True
            break
    
    st.session_state.actions_taken.append({
        'name': f"Comando: {command[:30]}...",
        'command': command,
        'correct': is_correct,
        'time': datetime.now().strftime("%H:%M:%S")
    })
    
    if is_correct:
        add_log(f"✅ Comando ejecutado: {command[:40]}...", "success")
        st.session_state.system_health = min(100, st.session_state.system_health + 15)
        
        target = attack.get('target_system')
        if target in st.session_state.systems_status:
            st.session_state.systems_status[target] = 'protected'
    else:
        add_log(f"⚠️ Comando ejecutado pero sin efecto directo", "warning")

# ============================================
# PANTALLA DE RESULTADO DE MISIÓN
# ============================================

def render_mission_result():
    result = st.session_state.mission_result
    attack = st.session_state.current_attack
    
    # Calcular estadísticas
    time_taken = st.session_state.current_attack['time_limit'] - st.session_state.time_remaining
    correct_actions = sum(1 for a in st.session_state.actions_taken if a['correct'])
    total_actions = len(st.session_state.actions_taken)
    perfect = st.session_state.system_health == 100
    
    if result == 'victory':
        score = calculate_score(time_taken, st.session_state.system_health, perfect)
        xp_earned = score // 10
        
        st.markdown(f"""
        <div class="result-modal result-victory">
            <div class="result-icon">🏆</div>
            <div class="result-title" style="color: #00ff88;">¡VICTORIA!</div>
            <p style="font-size: 1.3rem; color: #aaa;">Has neutralizado exitosamente el ataque</p>
            <h3 style="color: #00ffff;">{attack['name']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Actualizar stats del jugador
        st.session_state.player_stats['missions_completed'] += 1
        st.session_state.player_stats['attacks_mitigated'] += 1
        st.session_state.player_stats['total_score'] += score
        add_xp(xp_earned)
        
        # Verificar logros
        if st.session_state.player_stats['missions_completed'] == 1:
            unlock_achievement('first_blood')
        if time_taken < 30:
            unlock_achievement('speed_demon')
        if perfect:
            unlock_achievement('perfect_defense')
            st.session_state.player_stats['perfect_defenses'] += 1
        
        # Mostrar estadísticas
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("🏆 Puntuación", f"{score:,}")
        with col2:
            st.metric("⭐ XP Ganado", f"+{xp_earned}")
        with col3:
            st.metric("❤️ Salud Final", f"{st.session_state.system_health}%")
        with col4:
            st.metric("⏱️ Tiempo", f"{time_taken}s")
        
    elif result == 'defeat':
        st.markdown(f"""
        <div class="result-modal result-defeat">
            <div class="result-icon">💀</div>
            <div class="result-title" style="color: #ff4444;">MISIÓN FALLIDA</div>
            <p style="font-size: 1.3rem; color: #aaa;">El sistema ha sido comprometido</p>
            <h3 style="color: #ff8888;">{attack['name']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # XP reducido por derrota
        xp_earned = 25
        add_xp(xp_earned)
        
    elif result == 'partial':
        score = calculate_score(time_taken, st.session_state.system_health, False) // 2
        xp_earned = score // 20
        
        st.markdown(f"""
        <div class="result-modal" style="border-color: #ff8800; box-shadow: 0 0 100px rgba(255, 136, 0, 0.5);">
            <div class="result-icon">⚠️</div>
            <div class="result-title" style="color: #ff8800;">VICTORIA PARCIAL</div>
            <p style="font-size: 1.3rem; color: #aaa;">Ataque contenido pero con daños significativos</p>
            <h3 style="color: #ffaa00;">{attack['name']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.session_state.player_stats['missions_completed'] += 1
        st.session_state.player_stats['total_score'] += score
        add_xp(xp_earned)
    
    else:  # abandoned
        st.markdown("""
        <div class="result-modal result-defeat">
            <div class="result-icon">🏃</div>
            <div class="result-title" style="color: #888;">MISIÓN ABANDONADA</div>
            <p style="font-size: 1.3rem; color: #666;">Has abandonado la misión</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Análisis del ataque
    st.markdown("---")
    st.markdown("""
    <div class="card-3d">
        <h3 style="color: #00ffff;">📊 ANÁLISIS POST-INCIDENTE</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Lo que hiciste bien")
        if correct_actions > 0:
            for action in st.session_state.actions_taken:
                if action['correct']:
                    st.markdown(f"✅ {action['name']}")
        else:
            st.markdown("*Ninguna acción correcta ejecutada*")
    
    with col2:
        st.markdown("### 📚 Soluciones óptimas")
        for solution_id in attack['solutions']['correct']:
            if solution_id in attack['solutions']['commands']:
                cmd = attack['solutions']['commands'][solution_id]
                st.code(cmd, language="bash")
    
    # Explicación educativa
    st.markdown("""
    <div class="card-3d" style="margin-top: 20px; border-color: #00ff88;">
        <h3 style="color: #00ff88;">🎓 APRENDE DE ESTE ATAQUE</h3>
    </div>
    """, unsafe_allow_html=True)
    
    explanations = {
        "sql_injection": """
        **SQL Injection** ocurre cuando un atacante inserta código SQL malicioso en campos de entrada.
        
        **Prevención:**
        - Usar consultas parametrizadas (Prepared Statements)
        - Implementar WAF con reglas anti-SQLi
        - Validar y sanitizar todas las entradas
        - Principio de mínimo privilegio en BD
        """,
        "ddos": """
        **DDoS (Distributed Denial of Service)** busca saturar los recursos del servidor.
        
        **Mitigación:**
        - Servicios de protección DDoS (Cloudflare, AWS Shield)
        - Rate limiting y geo-blocking
        - Escalado automático de infraestructura
        - Anycast para distribuir tráfico
        """,
        "ransomware": """
        **Ransomware** cifra archivos y exige rescate para descifrarlos.
        
        **Respuesta:**
        - Aislar inmediatamente sistemas afectados
        - NO pagar el rescate
        - Restaurar desde backups limpios
        - Preservar evidencia para investigación
        """,
        "phishing": """
        **Phishing** engaña a usuarios para robar credenciales o información.
        
        **Defensa:**
        - Capacitación continua de empleados
        - Filtros de correo avanzados
        - MFA obligatorio
        - Simulaciones de phishing periódicas
        """
    }
    
    attack_id = st.session_state.current_attack.get('id', '')
    if attack_id in explanations:
        st.markdown(explanations[attack_id])
    else:
        st.markdown(f"""
        Este tipo de ataque ({attack['name']}) requiere una respuesta rápida y coordinada.
        Las acciones clave son: contención, erradicación y recuperación.
        """)
    
    # Botones de navegación
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🏠 MENÚ PRINCIPAL", use_container_width=True):
            st.session_state.current_screen = 'menu'
            st.session_state.mission_result = None
            st.session_state.attack_active = False
            st.rerun()
    
    with col2:
        if st.button("🔄 REPETIR ESCENARIO", use_container_width=True):
            st.session_state.current_screen = 'mission_briefing'
            st.session_state.mission_result = None
            st.session_state.attack_active = False
            st.rerun()
    
    with col3:
        if st.button("➡️ SIGUIENTE ESCENARIO", use_container_width=True, type="primary"):
            # Rotar al siguiente escenario
            scenarios_list = list(SCENARIOS.keys())
            current_idx = scenarios_list.index(st.session_state.selected_scenario)
            next_idx = (current_idx + 1) % len(scenarios_list)
            st.session_state.selected_scenario = scenarios_list[next_idx]
            st.session_state.current_screen = 'mission_briefing'
            st.session_state.mission_result = None
            st.session_state.attack_active = False
            st.rerun()

# ============================================
# SIDEBAR DEL JUEGO
# ============================================

def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 20px 0;">
            <div style="font-size: 2rem;">🛡️</div>
            <div style="color: #00ffff; font-weight: bold;">SOC DEFENDER</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Perfil del jugador
        st.markdown(f"""
        <div class="stats-panel">
            <h4 style="color: #00ffff; margin-bottom: 15px;">👤 {st.session_state.player_stats['name']}</h4>
            <div class="stat-item">
                <span class="stat-label">Nivel</span>
                <span class="stat-value" style="color: #ffd700;">🎖️ {st.session_state.player_stats['level']}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">XP</span>
                <span class="stat-value" style="color: #00ffff;">{st.session_state.player_stats['xp']}/{st.session_state.player_stats['xp_to_next']}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Puntuación Total</span>
                <span class="stat-value" style="color: #00ff88;">{st.session_state.player_stats['total_score']:,}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Misiones</span>
                <span class="stat-value" style="color: #ff8800;">{st.session_state.player_stats['missions_completed']}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Ataques Mitigados</span>
                <span class="stat-value" style="color: #ff4444;">{st.session_state.player_stats['attacks_mitigated']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Barra de XP
        xp_percent = (st.session_state.player_stats['xp'] / st.session_state.player_stats['xp_to_next']) * 100
        st.markdown(f"""
        <div style="margin: 10px 0;">
            <div style="color: #888; font-size: 0.8rem; margin-bottom: 5px;">Progreso de Nivel</div>
            <div class="progress-gaming">
                <div class="progress-fill" style="width: {xp_percent}%; background: linear-gradient(90deg, #ffd700, #ff8800);"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Navegación rápida
        st.markdown("### 🧭 Navegación")
        
        if st.button("🏠 Menú Principal", use_container_width=True, key="nav_menu"):
            st.session_state.current_screen = 'menu'
            st.session_state.attack_active = False
            st.session_state.mission_result = None
            st.rerun()
        
        if st.button("📚 Tutorial", use_container_width=True, key="nav_tutorial"):
            st.session_state.current_screen = 'tutorial'
            st.rerun()
        
        st.markdown("---")
        
        # Logros
        st.markdown("### 🏆 Logros")
        unlocked = len(st.session_state.player_stats['achievements'])
        total = len(ACHIEVEMENTS)
        st.progress(unlocked / total)
        st.caption(f"{unlocked}/{total} desbloqueados")
        
        if st.session_state.player_stats['achievements']:
            for ach_id in st.session_state.player_stats['achievements'][:3]:
                ach = ACHIEVEMENTS[ach_id]
                st.markdown(f"🏅 {ach['name']}")
        
        st.markdown("---")
        
        # Créditos
        st.markdown("""
        <div style="text-align: center; color: #666; font-size: 0.75rem;">
            <p>SOC DEFENDER v1.0</p>
            <p>Simulador Educativo de Ciberseguridad</p>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# CONTROLADOR PRINCIPAL
# ============================================

def main():
    render_sidebar()
    
    # Router de pantallas
    if st.session_state.current_screen == 'menu':
        render_main_menu()
    elif st.session_state.current_screen == 'tutorial':
        render_tutorial()
    elif st.session_state.current_screen == 'mission_briefing':
        render_mission_briefing()
    elif st.session_state.current_screen == 'mission':
        render_mission()
    else:
        render_main_menu()

if __name__ == "__main__":
    main()