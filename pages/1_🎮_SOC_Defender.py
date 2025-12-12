"""
🎮 SOC DEFENDER - Juego de Simulación de Ciberseguridad
Versión mejorada con mejor jugabilidad e interacciones
"""

import streamlit as st
import random
import time
from datetime import datetime
import json

# ============================================
# CONFIGURACIÓN
# ============================================
st.set_page_config(
    page_title="🎮 SOC DEFENDER - Game",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# CSS DEL JUEGO
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 50%, #0d1b2a 100%);
    }
    
    /* TÍTULO DEL JUEGO */
    .game-title {
        font-family: 'Orbitron', monospace;
        font-size: 3.5rem;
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
    
    /* PANEL DE ATAQUE */
    .attack-alert {
        background: linear-gradient(145deg, rgba(255,0,0,0.15), rgba(139,0,0,0.25));
        border: 3px solid #ff0000;
        border-radius: 20px;
        padding: 30px;
        margin: 20px 0;
        animation: pulse-danger 1.5s infinite;
        position: relative;
    }
    
    @keyframes pulse-danger {
        0%, 100% { box-shadow: 0 0 20px rgba(255,0,0,0.5); }
        50% { box-shadow: 0 0 50px rgba(255,0,0,0.8), 0 0 100px rgba(255,0,0,0.4); }
    }
    
    /* BARRA DE SALUD */
    .health-bar-container {
        background: rgba(0,0,0,0.5);
        border-radius: 15px;
        padding: 5px;
        border: 2px solid #333;
        margin: 10px 0;
    }
    
    .health-bar {
        height: 30px;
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
        animation: health-shine 2s infinite;
    }
    
    @keyframes health-shine {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* TARJETA DE ESCENARIO */
    .scenario-card {
        background: linear-gradient(145deg, #1a2a3a, #0d1520);
        border-radius: 20px;
        padding: 30px;
        margin: 15px 0;
        border: 3px solid;
        transition: all 0.4s ease;
        cursor: pointer;
    }
    
    .scenario-card:hover {
        transform: translateY(-10px) scale(1.02);
    }
    
    /* TERMINAL */
    .game-terminal {
        background: #000;
        border: 2px solid #00ff00;
        border-radius: 15px;
        padding: 20px;
        font-family: 'Share Tech Mono', monospace;
        max-height: 300px;
        overflow-y: auto;
    }
    
    .terminal-line {
        margin: 5px 0;
        font-size: 0.9rem;
    }
    
    /* BOTÓN DE ACCIÓN */
    .action-btn {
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
    
    .action-btn:hover {
        background: #00ffff;
        color: #000;
        box-shadow: 0 0 30px rgba(0,255,255,0.5);
    }
    
    .action-btn-correct {
        border-color: #00ff88;
        color: #00ff88;
    }
    
    .action-btn-wrong {
        border-color: #ff4444;
        color: #ff4444;
    }
    
    /* SERVIDOR/SISTEMA */
    .system-node {
        background: linear-gradient(145deg, #1a2a3a, #0d1520);
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        margin: 10px;
        transition: all 0.3s ease;
    }
    
    .system-node.under-attack {
        border-color: #ff0000;
        animation: shake 0.5s infinite;
        box-shadow: 0 0 30px rgba(255,0,0,0.5);
    }
    
    .system-node.protected {
        border-color: #00ff88;
        box-shadow: 0 0 20px rgba(0,255,136,0.3);
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }
    
    /* RESULTADO */
    .result-victory {
        background: linear-gradient(145deg, rgba(0,255,136,0.2), rgba(0,255,136,0.1));
        border: 3px solid #00ff88;
        border-radius: 25px;
        padding: 50px;
        text-align: center;
        animation: victory-glow 2s infinite;
    }
    
    @keyframes victory-glow {
        0%, 100% { box-shadow: 0 0 30px rgba(0,255,136,0.5); }
        50% { box-shadow: 0 0 60px rgba(0,255,136,0.8); }
    }
    
    .result-defeat {
        background: linear-gradient(145deg, rgba(255,0,0,0.2), rgba(255,0,0,0.1));
        border: 3px solid #ff4444;
        border-radius: 25px;
        padding: 50px;
        text-align: center;
    }
    
    /* STATS */
    .stat-box {
        background: rgba(0,0,0,0.5);
        border: 1px solid #00ffff;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
    }
    
    /* IOC BOX */
    .ioc-box {
        background: rgba(255,0,0,0.1);
        border-left: 4px solid #ff4444;
        padding: 12px 15px;
        margin: 8px 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.9rem;
        color: #ff8888;
        border-radius: 0 10px 10px 0;
    }
    
    /* GUIDE BOX */
    .guide-box {
        background: rgba(0,255,255,0.1);
        border: 1px solid #00ffff;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
    }
    
    .guide-command {
        background: #000;
        border-radius: 8px;
        padding: 10px 15px;
        font-family: 'Share Tech Mono', monospace;
        color: #00ff00;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# DATOS DEL JUEGO
# ============================================

SCENARIOS = {
    "bank": {
        "name": "🏦 Banco Nacional SecureBank",
        "description": "Sistema financiero con millones en transacciones diarias. Protege el core banking, la red de ATMs y los datos de clientes.",
        "difficulty": "Difícil",
        "color": "#00ff88",
        "icon": "🏦",
        "systems": {
            "core_banking": {"name": "Core Banking", "icon": "🏛️", "critical": True},
            "atm_network": {"name": "Red de ATMs", "icon": "🏧", "critical": True},
            "web_portal": {"name": "Portal Web", "icon": "🌐", "critical": False},
            "database": {"name": "Base de Datos", "icon": "🗄️", "critical": True},
            "email": {"name": "Email Server", "icon": "📧", "critical": False},
            "firewall": {"name": "Firewall", "icon": "🛡️", "critical": True}
        },
        "attacks": ["sql_injection", "ddos", "ransomware", "phishing", "credential_stuffing"]
    },
    "hospital": {
        "name": "🏥 Hospital Central de Emergencias",
        "description": "Centro médico con sistemas de vida críticos. Un ataque aquí puede poner vidas en riesgo.",
        "difficulty": "Crítico",
        "color": "#ff4444",
        "icon": "🏥",
        "systems": {
            "medical_records": {"name": "Historiales", "icon": "📋", "critical": True},
            "life_support": {"name": "Soporte Vital", "icon": "❤️", "critical": True},
            "pharmacy": {"name": "Farmacia", "icon": "💊", "critical": True},
            "imaging": {"name": "Imágenes", "icon": "🩻", "critical": False},
            "admin": {"name": "Admin", "icon": "💼", "critical": False},
            "iot": {"name": "IoT Médico", "icon": "📡", "critical": True}
        },
        "attacks": ["ransomware", "iot_exploit", "data_exfiltration", "phishing", "insider_threat"]
    },
    "government": {
        "name": "🏛️ Centro de Datos Gubernamental",
        "description": "Infraestructura crítica nacional con información clasificada. Máxima seguridad requerida.",
        "difficulty": "Extremo",
        "color": "#4488ff",
        "icon": "🏛️",
        "systems": {
            "classified": {"name": "BD Clasificada", "icon": "🔒", "critical": True},
            "citizen_portal": {"name": "Portal Ciudadano", "icon": "👥", "critical": False},
            "comms": {"name": "Comunicaciones", "icon": "📡", "critical": True},
            "backup": {"name": "Backup Center", "icon": "💾", "critical": True},
            "vpn": {"name": "VPN Gateway", "icon": "🔐", "critical": True},
            "scada": {"name": "SCADA", "icon": "⚙️", "critical": True}
        },
        "attacks": ["apt", "zero_day", "supply_chain", "dns_hijacking", "data_exfiltration"]
    },
    "enterprise": {
        "name": "🏢 TechCorp International",
        "description": "Empresa tecnológica con propiedad intelectual valiosa. Protege los secretos comerciales.",
        "difficulty": "Medio",
        "color": "#ff8800",
        "icon": "🏢",
        "systems": {
            "dev_servers": {"name": "Dev Servers", "icon": "💻", "critical": True},
            "hr": {"name": "RRHH", "icon": "👔", "critical": False},
            "cloud": {"name": "Cloud", "icon": "☁️", "critical": True},
            "crm": {"name": "CRM", "icon": "📊", "critical": False},
            "wifi": {"name": "WiFi", "icon": "📶", "critical": False},
            "endpoint": {"name": "Endpoints", "icon": "🖥️", "critical": True}
        },
        "attacks": ["phishing", "brute_force", "malware", "social_engineering", "credential_theft"]
    }
}

ATTACKS = {
    "sql_injection": {
        "name": "💉 SQL Injection",
        "severity": "Alta",
        "description": "Atacante inyectando código SQL malicioso en formularios de login del portal bancario.",
        "indicators": [
            "' OR '1'='1' -- detectado en campo de usuario",
            "UNION SELECT * FROM users detectado en parámetros",
            "Múltiples errores de sintaxis SQL en logs del servidor",
            "Intentos de acceso a tablas: users, accounts, transactions"
        ],
        "target": "database",
        "time_limit": 180,
        "damage_rate": 15,
        "solutions": {
            "correct": ["block_ip", "enable_waf", "isolate_db", "check_logs"],
            "commands": {
                "block_ip": "iptables -A INPUT -s 192.168.1.100 -j DROP",
                "enable_waf": "waf --enable --ruleset sql-injection --action block",
                "isolate_db": "network --isolate database-server --preserve-logs",
                "check_logs": "grep -r 'UNION SELECT\\|OR 1=1' /var/log/webapp/"
            },
            "descriptions": {
                "block_ip": "Bloquear IP del atacante en firewall",
                "enable_waf": "Activar reglas WAF contra SQL Injection",
                "isolate_db": "Aislar servidor de base de datos",
                "check_logs": "Analizar logs para encontrar más IOCs"
            }
        },
        "explanation": """
        **SQL Injection** ocurre cuando un atacante inserta código SQL malicioso en campos de entrada.
        
        **Por qué funciona la defensa:**
        - **Bloquear IP**: Detiene el ataque inmediato desde esa fuente
        - **WAF**: Detecta y bloquea patrones de SQLi automáticamente
        - **Aislar DB**: Previene acceso mientras se investiga
        - **Análisis de logs**: Identifica el alcance del ataque
        
        **Prevención a largo plazo:**
        - Usar Prepared Statements/Parameterized Queries
        - Validar y sanitizar todas las entradas
        - Principio de mínimo privilegio en BD
        """
    },
    "ddos": {
        "name": "🌊 Ataque DDoS",
        "severity": "Crítica",
        "description": "Ataque masivo de denegación de servicio desde botnet con 150,000+ IPs.",
        "indicators": [
            "Tráfico entrante: 50 Gbps (normal: 500 Mbps)",
            "150,000+ IPs únicas de origen detectadas",
            "Tipo: SYN Flood + HTTP Flood combinado",
            "Portal web respondiendo con timeout 504"
        ],
        "target": "web_portal",
        "time_limit": 120,
        "damage_rate": 25,
        "solutions": {
            "correct": ["enable_ddos_protection", "rate_limit", "geo_block", "cdn_activate"],
            "commands": {
                "enable_ddos_protection": "ddos-protect --enable --threshold 10000 --action scrub",
                "rate_limit": "nginx --rate-limit 100r/s --burst 50 --nodelay",
                "geo_block": "firewall --geo-block CN,RU,KP --temporary 24h",
                "cdn_activate": "cdn --activate cloudflare --under-attack-mode on"
            },
            "descriptions": {
                "enable_ddos_protection": "Activar protección DDoS con scrubbing",
                "rate_limit": "Limitar peticiones por segundo",
                "geo_block": "Bloquear tráfico de países sospechosos",
                "cdn_activate": "Activar CDN con modo bajo ataque"
            }
        },
        "explanation": """
        **DDoS (Distributed Denial of Service)** satura los recursos del servidor para hacerlo inaccesible.
        
        **Por qué funciona la defensa:**
        - **Protección DDoS**: Filtra tráfico malicioso en el borde
        - **Rate Limiting**: Limita impacto de cada IP
        - **Geo-blocking**: Reduce superficie de ataque
        - **CDN**: Distribuye carga y absorbe tráfico
        
        **Tipos de DDoS:**
        - Volumétricos (inundar ancho de banda)
        - Protocolo (explotar TCP/UDP)
        - Aplicación (agotar recursos del servidor)
        """
    },
    "ransomware": {
        "name": "🔐 Ransomware LockBit",
        "severity": "Crítica",
        "description": "Ransomware detectado cifrando archivos en servidores críticos. Nota de rescate encontrada.",
        "indicators": [
            "Archivos con extensión .lockbit apareciendo",
            "Proceso: crypt0r.exe consumiendo 100% CPU",
            "README_RESTORE.txt en múltiples carpetas",
            "Conexiones salientes a C2: 185.220.101.xxx:443"
        ],
        "target": "core_banking",
        "time_limit": 90,
        "damage_rate": 40,
        "solutions": {
            "correct": ["isolate_network", "kill_process", "block_c2", "restore_backup"],
            "commands": {
                "isolate_network": "network --emergency-disconnect --segment infected",
                "kill_process": "taskkill /F /IM crypt0r.exe && rm -rf /tmp/.hidden/",
                "block_c2": "firewall --block-outbound 185.220.101.0/24 --log",
                "restore_backup": "backup --restore --point last-clean --verify-integrity"
            },
            "descriptions": {
                "isolate_network": "Desconectar sistemas infectados inmediatamente",
                "kill_process": "Terminar proceso de cifrado",
                "block_c2": "Bloquear comunicación con servidor C2",
                "restore_backup": "Restaurar desde backup limpio verificado"
            }
        },
        "explanation": """
        **Ransomware** cifra archivos y pide rescate para descifrarlos.
        
        **Respuesta correcta:**
        1. **AISLAR** - Prevenir propagación (CRÍTICO: hacerlo PRIMERO)
        2. **Terminar proceso** - Detener el cifrado activo
        3. **Bloquear C2** - Cortar comunicación con atacantes
        4. **Restaurar** - Recuperar desde backup (NO PAGAR)
        
        **NUNCA pagar el rescate:**
        - No garantiza recuperación
        - Financia más ataques
        - Te marca como objetivo
        """
    },
    "phishing": {
        "name": "🎣 Campaña de Phishing",
        "severity": "Media",
        "description": "Empleados recibiendo correos falsos del 'departamento de TI' solicitando credenciales.",
        "indicators": [
            "Remitente: ti-soporte@securebank-verify.com (dominio falso)",
            "Link: hxxp://securebank-login.tk/verify",
            "10 empleados han reportado el correo",
            "2 empleados admiten haber ingresado credenciales"
        ],
        "target": "email",
        "time_limit": 240,
        "damage_rate": 10,
        "solutions": {
            "correct": ["block_domain", "reset_credentials", "quarantine_emails", "notify_users"],
            "commands": {
                "block_domain": "email-filter --block-domain securebank-verify.com securebank-login.tk",
                "reset_credentials": "ad --force-password-reset --users compromised.txt --notify",
                "quarantine_emails": "exchange --quarantine --subject 'verificar cuenta' --sender *verify.com",
                "notify_users": "notify --all-staff --template phishing-alert --urgent"
            },
            "descriptions": {
                "block_domain": "Bloquear dominios maliciosos en filtro de email",
                "reset_credentials": "Resetear contraseñas de usuarios comprometidos",
                "quarantine_emails": "Poner en cuarentena emails sospechosos",
                "notify_users": "Alertar a todos los empleados sobre el phishing"
            }
        },
        "explanation": """
        **Phishing** engaña a usuarios para que revelen credenciales o información sensible.
        
        **Indicadores de phishing:**
        - Dominios similares pero diferentes (typosquatting)
        - Urgencia artificial
        - Enlaces a sitios externos
        - Solicitud de credenciales
        
        **Defensa:**
        - Capacitación continua a empleados
        - Filtros de email avanzados
        - MFA obligatorio
        - Simulaciones periódicas de phishing
        """
    },
    "brute_force": {
        "name": "🔨 Fuerza Bruta",
        "severity": "Alta",
        "description": "50,000+ intentos de login contra panel de administración en 10 minutos.",
        "indicators": [
            "50,000+ intentos fallidos desde IP 203.0.113.42",
            "Objetivo: /admin/login.php usuario 'administrator'",
            "Patrón de diccionario: rockyou.txt detectado",
            "Velocidad: 83 intentos por segundo"
        ],
        "target": "web_portal",
        "time_limit": 150,
        "damage_rate": 12,
        "solutions": {
            "correct": ["block_attacker", "enable_captcha", "lockout_policy", "enable_mfa"],
            "commands": {
                "block_attacker": "iptables -A INPUT -s 203.0.113.42 -j DROP",
                "enable_captcha": "webapp --enable-captcha --after-attempts 3",
                "lockout_policy": "ad --set-lockout --attempts 5 --duration 30m --increment",
                "enable_mfa": "auth --require-mfa --scope admin-users --grace-period 0"
            },
            "descriptions": {
                "block_attacker": "Bloquear IP del atacante",
                "enable_captcha": "Activar CAPTCHA tras 3 intentos",
                "lockout_policy": "Configurar bloqueo de cuenta",
                "enable_mfa": "Forzar MFA para administradores"
            }
        },
        "explanation": """
        **Fuerza Bruta** prueba muchas contraseñas hasta encontrar la correcta.
        
        **Defensa en capas:**
        1. **Bloqueo de IP**: Detiene el ataque inmediato
        2. **CAPTCHA**: Dificulta automatización
        3. **Lockout**: Limita intentos por cuenta
        4. **MFA**: Hace inútil la contraseña sola
        
        **Mejores prácticas:**
        - Contraseñas fuertes y únicas
        - Rate limiting por IP y por cuenta
        - Monitoreo de intentos fallidos
        """
    },
    "apt": {
        "name": "🕵️ APT (Amenaza Persistente Avanzada)",
        "severity": "Crítica",
        "description": "Grupo APT29 detectado con presencia prolongada en la red. Movimiento lateral activo.",
        "indicators": [
            "Beacon Cobalt Strike detectado (cada 60s)",
            "Movimiento lateral: PSEXEC hacia 5 servidores",
            "Exfiltración: 2GB/día hacia Tor exit nodes",
            "Persistencia: Tarea programada 'WindowsUpdate' falsa"
        ],
        "target": "classified",
        "time_limit": 300,
        "damage_rate": 50,
        "solutions": {
            "correct": ["full_isolation", "forensic_capture", "credential_reset", "threat_hunt"],
            "commands": {
                "full_isolation": "network --emergency-isolation --all-segments --preserve-evidence",
                "forensic_capture": "forensics --memory-dump --all-servers --chain-of-custody",
                "credential_reset": "ad --global-password-reset --include-service-accounts",
                "threat_hunt": "edr --threat-hunt --ioc-file apt29_indicators.json --deep-scan"
            },
            "descriptions": {
                "full_isolation": "Aislar toda la red preservando evidencia",
                "forensic_capture": "Capturar memoria de todos los servidores",
                "credential_reset": "Resetear TODAS las credenciales",
                "threat_hunt": "Buscar más indicadores del APT"
            }
        },
        "explanation": """
        **APT (Advanced Persistent Threat)** son atacantes sofisticados con recursos y tiempo.
        
        **Características:**
        - Acceso prolongado (meses/años)
        - Técnicas avanzadas de evasión
        - Objetivos específicos (espionaje, sabotaje)
        - Patrocinados por estados-nación
        
        **Respuesta:**
        - Requiere investigación forense completa
        - Asumir que TODO está comprometido
        - Reconstruir desde cero si es necesario
        - Involucrar autoridades/CERTs nacionales
        """
    },
    "zero_day": {
        "name": "💀 Exploit Zero-Day",
        "severity": "Crítica",
        "description": "Exploit desconocido explotando vulnerabilidad sin parche en el gateway VPN.",
        "indicators": [
            "EDR: 'Unknown threat - heuristic detection'",
            "Proceso legítimo (svchost.exe) con comportamiento anómalo",
            "Técnicas de evasión de sandbox detectadas",
            "Conexiones a IPs no categorizadas"
        ],
        "target": "vpn",
        "time_limit": 120,
        "damage_rate": 45,
        "solutions": {
            "correct": ["behavior_block", "network_isolation", "memory_forensics", "vendor_alert"],
            "commands": {
                "behavior_block": "edr --enable-behavior-blocking --aggressive --quarantine-on-detect",
                "network_isolation": "firewall --emergency --block-all --except management-vlan",
                "memory_forensics": "volatility --capture-all --analyze --yara custom_rules.yar",
                "vendor_alert": "ticket --vendor --priority critical --attach-samples --nda"
            },
            "descriptions": {
                "behavior_block": "Bloquear por comportamiento, no por firma",
                "network_isolation": "Aislar red permitiendo solo gestión",
                "memory_forensics": "Analizar memoria para entender el exploit",
                "vendor_alert": "Alertar al vendor del producto afectado"
            }
        },
        "explanation": """
        **Zero-Day** es una vulnerabilidad sin parche conocido.
        
        **Por qué es peligroso:**
        - Sin firma para detectar
        - Sin parche para corregir
        - El atacante tiene ventaja total
        
        **Defensa:**
        - Detección por comportamiento (no firmas)
        - Sandboxing y aislamiento
        - Micro-segmentación de red
        - Threat intelligence proactiva
        """
    },
    "iot_exploit": {
        "name": "📡 Exploit IoT Médico",
        "severity": "Crítica",
        "description": "Vulnerabilidad explotada en bombas de infusión conectadas. Posible alteración de dosis.",
        "indicators": [
            "CVE-2024-1234 explotado en dispositivos Baxter",
            "Firmware modificado en 3 dispositivos",
            "Puerto 23 (telnet) abierto sin autorización",
            "Tráfico anómalo desde dispositivos médicos"
        ],
        "target": "iot",
        "time_limit": 60,
        "damage_rate": 60,
        "solutions": {
            "correct": ["segment_iot", "manual_override", "disable_telnet", "vendor_patch"],
            "commands": {
                "segment_iot": "network --create-vlan iot-quarantine --isolate-from-all",
                "manual_override": "alert --clinical-staff --switch-to-manual-mode --priority critical",
                "disable_telnet": "iot-mgmt --disable-service telnet --all-devices --force",
                "vendor_patch": "patch --vendor baxter --emergency --verify-before-deploy"
            },
            "descriptions": {
                "segment_iot": "Aislar todos los dispositivos IoT",
                "manual_override": "Cambiar a modo manual (vidas en riesgo)",
                "disable_telnet": "Deshabilitar servicios inseguros",
                "vendor_patch": "Aplicar parche de emergencia del vendor"
            }
        },
        "explanation": """
        **IoT Médico** presenta riesgos únicos porque afecta vidas humanas.
        
        **Problemas comunes en IoT:**
        - Contraseñas por defecto
        - Servicios inseguros activos (telnet, ftp)
        - Firmware desactualizado
        - Falta de segmentación
        
        **Respuesta prioritaria:**
        1. Proteger vidas (modo manual)
        2. Aislar dispositivos
        3. Notificar personal clínico
        4. Investigar y parchear
        """
    },
    "data_exfiltration": {
        "name": "📤 Exfiltración de Datos",
        "severity": "Crítica",
        "description": "100GB de datos de pacientes siendo transferidos a servidor externo vía DNS tunneling.",
        "indicators": [
            "100GB transferidos a IP 45.33.32.156",
            "Protocolo: DNS tunneling (queries TXT sospechosas)",
            "Datos: base de datos de pacientes (PHI/PII)",
            "Origen: servidor de historiales médicos"
        ],
        "target": "medical_records",
        "time_limit": 60,
        "damage_rate": 65,
        "solutions": {
            "correct": ["block_dns_tunnel", "isolate_server", "legal_notify", "forensics"],
            "commands": {
                "block_dns_tunnel": "dns --block-txt-queries --log-all --alert-on-anomaly",
                "isolate_server": "network --isolate medical-records --preserve-state",
                "legal_notify": "incident --notify legal,compliance --type data-breach --timeline 72h",
                "forensics": "forensics --full-capture --chain-of-custody --export-timeline"
            },
            "descriptions": {
                "block_dns_tunnel": "Bloquear DNS tunneling inmediatamente",
                "isolate_server": "Aislar servidor origen preservando evidencia",
                "legal_notify": "Notificar a legal (requisito HIPAA: 72h)",
                "forensics": "Captura forense completa para investigación"
            }
        },
        "explanation": """
        **Data Exfiltration** es el robo de datos sensibles.
        
        **Técnicas comunes:**
        - DNS tunneling (datos en queries DNS)
        - HTTPS a dominios legítimos
        - Esteganografía en imágenes
        - Canales encubiertos
        
        **Obligaciones legales:**
        - HIPAA: Notificar en 72 horas
        - GDPR: Notificar en 72 horas
        - Documentar todo para evidencia
        """
    },
    "credential_stuffing": {
        "name": "🔑 Credential Stuffing",
        "severity": "Alta",
        "description": "Atacantes usando credenciales filtradas de otras brechas para acceder a cuentas.",
        "indicators": [
            "10,000 intentos desde 500 IPs diferentes",
            "Tasa de éxito: 2% (200 cuentas comprometidas)",
            "Credenciales coinciden con breach de LinkedIn 2021",
            "Accesos desde ubicaciones geográficas imposibles"
        ],
        "target": "web_portal",
        "time_limit": 200,
        "damage_rate": 18,
        "solutions": {
            "correct": ["rate_limit", "force_reset", "enable_mfa", "check_breach"],
            "commands": {
                "rate_limit": "waf --rate-limit 5/min --per-ip --action challenge",
                "force_reset": "ad --force-reset --users compromised.txt --notify-email",
                "enable_mfa": "auth --require-mfa --all-users --grace-period 24h",
                "check_breach": "haveibeenpwned --api --check-all-users --export-results"
            },
            "descriptions": {
                "rate_limit": "Limitar intentos por IP con desafío",
                "force_reset": "Forzar cambio de contraseña a comprometidos",
                "enable_mfa": "Activar MFA para todos los usuarios",
                "check_breach": "Verificar si credenciales están en breaches"
            }
        },
        "explanation": """
        **Credential Stuffing** usa credenciales de brechas previas.
        
        **Por qué funciona:**
        - Usuarios reutilizan contraseñas
        - Brechas masivas disponibles (billions)
        - Fácil de automatizar
        
        **Defensa:**
        - MFA elimina el problema
        - Monitorear credenciales filtradas
        - Educar sobre contraseñas únicas
        - Rate limiting inteligente
        """
    },
    "malware": {
        "name": "🦠 Infección Emotet",
        "severity": "Alta",
        "description": "Troyano Emotet detectado propagándose vía macros de Excel en 15 equipos.",
        "indicators": [
            "Emotet detectado por firmas AV en 15 endpoints",
            "Vector: macros en documento Excel 'Invoice_2024.xlsm'",
            "C2 activo: comunicaciones cada 5 minutos",
            "Módulo de robo de credenciales de navegador activo"
        ],
        "target": "endpoint",
        "time_limit": 180,
        "damage_rate": 20,
        "solutions": {
            "correct": ["quarantine_endpoints", "block_macros", "scan_network", "update_av"],
            "commands": {
                "quarantine_endpoints": "edr --quarantine --hostnames infected_list.txt --preserve-evidence",
                "block_macros": "gpo --disable-macros --scope all-workstations --immediate",
                "scan_network": "av --scan-network 192.168.0.0/16 --deep --report",
                "update_av": "av --update-signatures --force --all-endpoints"
            },
            "descriptions": {
                "quarantine_endpoints": "Poner en cuarentena equipos infectados",
                "block_macros": "Deshabilitar macros en toda la organización",
                "scan_network": "Escanear red completa buscando más infecciones",
                "update_av": "Actualizar firmas de antivirus"
            }
        },
        "explanation": """
        **Emotet** es un troyano modular muy peligroso.
        
        **Capacidades:**
        - Robo de credenciales
        - Propagación por red
        - Descarga de payloads adicionales
        - Persistencia avanzada
        
        **Respuesta:**
        - Cuarentena inmediata
        - Bloquear vector (macros)
        - Buscar en toda la red
        - Reimaginar equipos infectados
        """
    },
    "insider_threat": {
        "name": "👤 Amenaza Interna",
        "severity": "Alta",
        "description": "Empleado descargando 50GB de datos sensibles fuera de horario, 3 días después de renunciar.",
        "indicators": [
            "Usuario: jsmith descargando 50GB de OneDrive",
            "Acceso a carpetas fuera de su departamento",
            "Horario: 2:00 AM - 5:00 AM (inusual)",
            "RRHH confirma: renuncia presentada hace 3 días"
        ],
        "target": "cloud",
        "time_limit": 60,
        "damage_rate": 35,
        "solutions": {
            "correct": ["revoke_access", "dlp_block", "preserve_evidence", "hr_legal"],
            "commands": {
                "revoke_access": "ad --disable-user jsmith --revoke-all-sessions --immediate",
                "dlp_block": "dlp --block-transfer --user jsmith --all-channels --alert",
                "preserve_evidence": "forensics --preserve --user jsmith --legal-hold --chain-custody",
                "hr_legal": "notify --hr --legal --subject 'insider-incident' --priority critical"
            },
            "descriptions": {
                "revoke_access": "Revocar todos los accesos inmediatamente",
                "dlp_block": "Bloquear transferencia de datos",
                "preserve_evidence": "Preservar evidencia con cadena de custodia",
                "hr_legal": "Coordinar con RRHH y Legal"
            }
        },
        "explanation": """
        **Insider Threat** viene de dentro de la organización.
        
        **Indicadores de riesgo:**
        - Renuncia reciente o despido próximo
        - Acceso fuera de horario
        - Descarga masiva de datos
        - Acceso a información fuera de su rol
        
        **Respuesta:**
        - Actuar silenciosamente primero
        - Preservar evidencia legal
        - Coordinar con RRHH y Legal
        - Documentar todo meticulosamente
        """
    },
    "supply_chain": {
        "name": "📦 Ataque Supply Chain",
        "severity": "Crítica",
        "description": "Actualización de software legítimo (SolarWinds) comprometida con backdoor.",
        "indicators": [
            "Hash de actualización no coincide con vendor",
            "Backdoor en DLL: OrionImprovementBusinessLayer",
            "500 servidores ejecutan versión comprometida",
            "C2 encubierto en DNS: avsvmcloud.com"
        ],
        "target": "backup",
        "time_limit": 240,
        "damage_rate": 70,
        "solutions": {
            "correct": ["rollback_update", "block_c2", "audit_systems", "vendor_contact"],
            "commands": {
                "rollback_update": "patch --rollback solarwinds --version 2019.4 --verify-hash",
                "block_c2": "dns --sinkhole avsvmcloud.com --all-resolvers --log",
                "audit_systems": "inventory --scan-all --verify-hashes --compare-baseline",
                "vendor_contact": "ticket --vendor solarwinds --severity critical --request-iocs"
            },
            "descriptions": {
                "rollback_update": "Revertir a versión limpia conocida",
                "block_c2": "Bloquear dominio C2 en DNS",
                "audit_systems": "Auditar todos los sistemas afectados",
                "vendor_contact": "Contactar vendor para obtener IOCs"
            }
        },
        "explanation": """
        **Supply Chain Attack** compromete software legítimo en su origen.
        
        **Por qué es devastador:**
        - Software viene firmado y "legítimo"
        - Bypass de controles de seguridad
        - Afecta a miles de organizaciones
        - Difícil de detectar
        
        **Lecciones (SolarWinds):**
        - Verificar integridad de actualizaciones
        - Monitorear comportamiento post-actualización
        - Segmentar red para limitar impacto
        - Threat intelligence proactiva
        """
    },
    "social_engineering": {
        "name": "🎭 Ingeniería Social (Vishing)",
        "severity": "Media",
        "description": "Atacante llamando haciéndose pasar por soporte de Microsoft, convenció a empleado de instalar TeamViewer.",
        "indicators": [
            "5 empleados reportan llamada de 'Microsoft Security'",
            "Solicitan instalar TeamViewer para 'limpiar virus'",
            "1 empleado dio acceso remoto a su equipo",
            "Número origen: +1-800-XXX-XXXX (spoofed)"
        ],
        "target": "endpoint",
        "time_limit": 120,
        "damage_rate": 15,
        "solutions": {
            "correct": ["disconnect_pc", "scan_system", "awareness_alert", "block_remote"],
            "commands": {
                "disconnect_pc": "network --disconnect --hostname victim-pc-01 --preserve-state",
                "scan_system": "edr --full-scan --hostname victim-pc-01 --quarantine-threats",
                "awareness_alert": "notify --all-staff --template vishing-alert --include-example",
                "block_remote": "gpo --block-apps teamviewer,anydesk,logmein --scope all-workstations"
            },
            "descriptions": {
                "disconnect_pc": "Desconectar equipo comprometido de la red",
                "scan_system": "Escaneo completo del sistema afectado",
                "awareness_alert": "Alertar a todos sobre el ataque de vishing",
                "block_remote": "Bloquear herramientas de acceso remoto"
            }
        },
        "explanation": """
        **Vishing** (Voice Phishing) usa llamadas telefónicas para engañar.
        
        **Tácticas comunes:**
        - Hacerse pasar por soporte técnico
        - Crear urgencia (virus, problema grave)
        - Solicitar instalación de software
        - Pedir credenciales por teléfono
        
        **Defensa:**
        - Nunca dar acceso por llamada no solicitada
        - Verificar identidad por canales oficiales
        - Capacitación continua a empleados
        - Simulaciones de ingeniería social
        """
    },
    "dns_hijacking": {
        "name": "🌐 DNS Hijacking",
        "severity": "Alta",
        "description": "Registros DNS del portal gubernamental modificados, redirigiendo a sitio falso.",
        "indicators": [
            "portal.gobierno.com resuelve a IP no autorizada",
            "Certificado SSL inválido en portal",
            "Usuarios reportan página de login diferente",
            "NS records modificados sin autorización"
        ],
        "target": "citizen_portal",
        "time_limit": 90,
        "damage_rate": 40,
        "solutions": {
            "correct": ["restore_dns", "enable_dnssec", "notify_registrar", "user_warning"],
            "commands": {
                "restore_dns": "dns --restore-from-backup --zone gobierno.com --verify",
                "enable_dnssec": "dnssec --enable --zone gobierno.com --sign-zone",
                "notify_registrar": "registrar --emergency-contact --report-hijack --lock-domain",
                "user_warning": "notify --public --channels all --message 'no-ingresar-credenciales'"
            },
            "descriptions": {
                "restore_dns": "Restaurar registros DNS desde backup",
                "enable_dnssec": "Activar DNSSEC para prevenir futuros ataques",
                "notify_registrar": "Notificar al registrador del dominio",
                "user_warning": "Advertir a usuarios que no ingresen datos"
            }
        },
        "explanation": """
        **DNS Hijacking** modifica registros DNS para redirigir tráfico.
        
        **Métodos:**
        - Comprometer cuenta del registrador
        - Explotar vulnerabilidades de DNS
        - BGP hijacking
        - Cache poisoning
        
        **Protección:**
        - DNSSEC (firma criptográfica)
        - Monitoreo de cambios DNS
        - MFA en cuenta de registrador
        - Registry lock en dominios críticos
        """
    },
    "credential_theft": {
        "name": "🔓 Robo de Credenciales",
        "severity": "Alta",
        "description": "Keylogger detectado en estaciones de desarrollo, capturando credenciales de GitHub y AWS.",
        "indicators": [
            "Proceso keylog.exe en 3 estaciones dev",
            "Exfiltración a pastebin.com detectada",
            "Credenciales de GitHub/AWS potencialmente comprometidas",
            "Conexión persistente a 192.99.XXX.XXX"
        ],
        "target": "dev_servers",
        "time_limit": 120,
        "damage_rate": 35,
        "solutions": {
            "correct": ["kill_keylogger", "rotate_secrets", "audit_repos", "enforce_keys"],
            "commands": {
                "kill_keylogger": "edr --kill-process keylog.exe --cleanup --all-endpoints",
                "rotate_secrets": "vault --rotate-all --scope dev-team --notify --log",
                "audit_repos": "git --audit-commits --last 30d --check-secrets --revoke-exposed",
                "enforce_keys": "auth --require-hardware-keys --group developers --grace 0"
            },
            "descriptions": {
                "kill_keylogger": "Terminar keylogger y limpiar persistencia",
                "rotate_secrets": "Rotar todas las credenciales/secrets",
                "audit_repos": "Auditar repositorios por secrets expuestos",
                "enforce_keys": "Forzar uso de llaves hardware (YubiKey)"
            }
        },
        "explanation": """
        **Credential Theft** roba credenciales para acceso no autorizado.
        
        **Técnicas:**
        - Keyloggers
        - Memory scrapers
        - Phishing
        - Pass-the-hash
        
        **Para desarrolladores:**
        - Nunca commitear secrets
        - Usar gestores de secrets
        - Hardware keys para auth
        - Auditoría regular de accesos
        """
    }
}

# Achievements/Logros
ACHIEVEMENTS = {
    "first_blood": {"name": "🩸 First Blood", "desc": "Completa tu primera misión", "xp": 100},
    "speed_demon": {"name": "⚡ Speed Demon", "desc": "Mitiga en menos de 30 segundos", "xp": 250},
    "perfect_defense": {"name": "🏆 Defensa Perfecta", "desc": "Completa sin daño", "xp": 500},
    "scenario_master": {"name": "🎯 Scenario Master", "desc": "Completa los 4 escenarios", "xp": 1000},
    "command_expert": {"name": "💻 Command Expert", "desc": "Usa 20 comandos diferentes", "xp": 300},
    "ransomware_killer": {"name": "🔐 Ransomware Killer", "desc": "Detén 3 ransomware", "xp": 400}
}

# ============================================
# INICIALIZACIÓN DEL ESTADO
# ============================================
def init_game_state():
    defaults = {
        'game_screen': 'menu',  # menu, scenario_select, briefing, playing, result
        'selected_scenario': None,
        'current_attack': None,
        'system_health': 100,
        'time_remaining': 0,
        'attack_active': False,
        'actions_taken': [],
        'correct_actions': 0,
        'game_logs': [],
        'mission_result': None,
        'systems_status': {},
        'player': {
            'name': 'Analista',
            'level': 1,
            'xp': 0,
            'xp_next': 500,
            'missions': 0,
            'perfect': 0,
            'achievements': [],
            'commands_used': set(),
            'scenarios_completed': set()
        },
        'show_guide': False,
        'game_started_time': None
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_game_state()

# ============================================
# FUNCIONES DEL JUEGO
# ============================================
def add_log(message, log_type="info"):
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.game_logs.append({
        'time': timestamp,
        'message': message,
        'type': log_type
    })
    if len(st.session_state.game_logs) > 50:
        st.session_state.game_logs = st.session_state.game_logs[-50:]

def add_xp(amount):
    st.session_state.player['xp'] += amount
    while st.session_state.player['xp'] >= st.session_state.player['xp_next']:
        st.session_state.player['xp'] -= st.session_state.player['xp_next']
        st.session_state.player['level'] += 1
        st.session_state.player['xp_next'] = int(st.session_state.player['xp_next'] * 1.5)
        add_log(f"🎉 ¡NIVEL {st.session_state.player['level']}!", "success")

def unlock_achievement(ach_id):
    if ach_id not in st.session_state.player['achievements']:
        ach = ACHIEVEMENTS[ach_id]
        st.session_state.player['achievements'].append(ach_id)
        add_xp(ach['xp'])
        add_log(f"🏆 LOGRO: {ach['name']}", "success")

def calculate_score():
    time_taken = st.session_state.current_attack['time_limit'] - st.session_state.time_remaining
    health = st.session_state.system_health
    correct = st.session_state.correct_actions
    
    base = 1000
    time_bonus = max(0, (180 - time_taken) * 3)
    health_bonus = health * 5
    correct_bonus = correct * 100
    
    return int(base + time_bonus + health_bonus + correct_bonus)

def start_attack():
    scenario = SCENARIOS[st.session_state.selected_scenario]
    attack_id = random.choice(scenario['attacks'])
    attack = ATTACKS[attack_id].copy()
    attack['id'] = attack_id
    
    st.session_state.current_attack = attack
    st.session_state.attack_active = True
    st.session_state.system_health = 100
    st.session_state.time_remaining = attack['time_limit']
    st.session_state.actions_taken = []
    st.session_state.correct_actions = 0
    st.session_state.game_logs = []
    st.session_state.mission_result = None
    st.session_state.game_started_time = time.time()
    
    # Estado de sistemas
    st.session_state.systems_status = {
        sys_id: 'online' for sys_id in scenario['systems'].keys()
    }
    if attack.get('target') in st.session_state.systems_status:
        st.session_state.systems_status[attack['target']] = 'under_attack'
    
    add_log("🚨 ¡ALERTA DE SEGURIDAD!", "error")
    add_log(f"Detectado: {attack['name']}", "warning")

def execute_action(action_id, is_correct):
    attack = st.session_state.current_attack
    action_name = attack['solutions']['descriptions'].get(action_id, action_id)
    command = attack['solutions']['commands'].get(action_id, "")
    
    st.session_state.actions_taken.append({
        'id': action_id,
        'name': action_name,
        'command': command,
        'correct': is_correct,
        'time': datetime.now().strftime("%H:%M:%S")
    })
    
    st.session_state.player['commands_used'].add(action_id)
    
    if is_correct:
        st.session_state.correct_actions += 1
        st.session_state.system_health = min(100, st.session_state.system_health + 15)
        add_log(f"✅ {action_name} - ¡EFECTIVO!", "success")
        
        # Marcar sistema como protegido
        target = attack.get('target')
        if target in st.session_state.systems_status:
            st.session_state.systems_status[target] = 'protected'
        
        # Verificar victoria
        if st.session_state.correct_actions >= 3:
            st.session_state.attack_active = False
            st.session_state.mission_result = 'victory'
            add_log("🎉 ¡ATAQUE NEUTRALIZADO!", "success")
    else:
        st.session_state.system_health = max(0, st.session_state.system_health - 5)
        add_log(f"⚠️ {action_name} - No es la acción óptima", "warning")

def check_command(command_input):
    attack = st.session_state.current_attack
    command_lower = command_input.lower().strip()
    
    for action_id, correct_cmd in attack['solutions']['commands'].items():
        # Verificar si partes clave del comando coinciden
        key_parts = correct_cmd.lower().split()[:3]
        if all(part in command_lower for part in key_parts if len(part) > 2):
            execute_action(action_id, action_id in attack['solutions']['correct'])
            return True
    
    # Comando no reconocido
    add_log(f"❓ Comando no reconocido: {command_input[:40]}...", "warning")
    return False

# ============================================
# PANTALLAS DEL JUEGO
# ============================================

def render_menu():
    st.markdown('<div class="game-title">🎮 SOC DEFENDER</div>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #00ffff; font-size: 1.3rem; letter-spacing: 5px;">SIMULADOR DE CIBERSEGURIDAD</p>', unsafe_allow_html=True)
    
    # Stats del jugador
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="stat-box">
            <div style="font-size: 2rem; color: #ffd700;">🎖️</div>
            <div style="color: #00ffff; font-size: 1.5rem; font-weight: bold;">Nivel {st.session_state.player['level']}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-box">
            <div style="font-size: 2rem; color: #00ff88;">⭐</div>
            <div style="color: #00ffff; font-size: 1.2rem;">{st.session_state.player['xp']}/{st.session_state.player['xp_next']} XP</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="stat-box">
            <div style="font-size: 2rem; color: #ff8800;">🎯</div>
            <div style="color: #00ffff; font-size: 1.2rem;">{st.session_state.player['missions']} Misiones</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="stat-box">
            <div style="font-size: 2rem; color: #ff00ff;">🏆</div>
            <div style="color: #00ffff; font-size: 1.2rem;">{len(st.session_state.player['achievements'])} Logros</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Opciones del menú
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="scenario-card" style="border-color: #ff00ff;">
            <div style="font-size: 4rem; text-align: center;">🎮</div>
            <h3 style="color: #ff00ff; text-align: center;">JUGAR</h3>
            <p style="color: #aaa; text-align: center;">Selecciona un escenario y defiende contra ciberataques en tiempo real</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("▶️ INICIAR PARTIDA", key="btn_play", use_container_width=True):
            st.session_state.game_screen = 'scenario_select'
            st.rerun()
    
    with col2:
        st.markdown("""
        <div class="scenario-card" style="border-color: #ffaa00;">
            <div style="font-size: 4rem; text-align: center;">📖</div>
            <h3 style="color: #ffaa00; text-align: center;">TUTORIAL</h3>
            <p style="color: #aaa; text-align: center;">Aprende sobre tipos de ataques, comandos y técnicas de defensa</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("📚 VER TUTORIAL", key="btn_tutorial", use_container_width=True):
            st.session_state.game_screen = 'tutorial'
            st.rerun()
    
    # Logros
    if st.session_state.player['achievements']:
        st.markdown("---")
        st.markdown("### 🏆 Logros Desbloqueados")
        cols = st.columns(min(4, len(st.session_state.player['achievements'])))
        for i, ach_id in enumerate(st.session_state.player['achievements'][:4]):
            with cols[i]:
                ach = ACHIEVEMENTS[ach_id]
                st.markdown(f"""
                <div style="background: rgba(255,215,0,0.1); border: 1px solid gold; border-radius: 10px; padding: 15px; text-align: center;">
                    <div style="font-size: 1.5rem;">{ach['name'].split()[0]}</div>
                    <div style="font-size: 0.8rem; color: gold;">{' '.join(ach['name'].split()[1:])}</div>
                </div>
                """, unsafe_allow_html=True)
    
    # Volver al menú principal
    st.markdown("---")
    if st.button("⬅️ Volver al Menú Principal", key="back_main"):
        st.switch_page("app.py")

def render_scenario_select():
    st.markdown('<div class="game-title">🎯 SELECCIONA ESCENARIO</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    scenarios_list = [
        ("bank", col1),
        ("hospital", col2),
        ("government", col1),
        ("enterprise", col2)
    ]
    
    for scenario_id, col in scenarios_list:
        scenario = SCENARIOS[scenario_id]
        with col:
            completed = "✅" if scenario_id in st.session_state.player['scenarios_completed'] else ""
            st.markdown(f"""
            <div class="scenario-card" style="border-color: {scenario['color']};">
                <div style="font-size: 4rem; text-align: center; color: {scenario['color']};">{scenario['icon']}</div>
                <h3 style="color: {scenario['color']}; text-align: center;">{scenario['name']} {completed}</h3>
                <p style="color: #aaa; text-align: center; font-size: 0.9rem;">{scenario['description']}</p>
                <div style="text-align: center; margin-top: 15px;">
                    <span style="background: {scenario['color']}; color: #000; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">
                        ⚔️ {scenario['difficulty']}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"🎮 JUGAR", key=f"play_{scenario_id}", use_container_width=True):
                st.session_state.selected_scenario = scenario_id
                st.session_state.game_screen = 'briefing'
                st.rerun()
    
    st.markdown("---")
    if st.button("⬅️ Volver al Menú", key="back_menu", use_container_width=True):
        st.session_state.game_screen = 'menu'
        st.rerun()

def render_briefing():
    scenario = SCENARIOS[st.session_state.selected_scenario]
    
    st.markdown(f"""
    <div style="background: linear-gradient(145deg, #1a2a3a, #0d1520); border: 3px solid {scenario['color']}; border-radius: 20px; padding: 30px; margin-bottom: 20px;">
        <h1 style="color: {scenario['color']}; text-align: center;">📋 BRIEFING DE MISIÓN</h1>
        <h2 style="color: #fff; text-align: center;">{scenario['name']}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <div class="guide-box">
            <h3 style="color: #00ffff;">📝 Descripción</h3>
            <p style="color: #ddd; font-size: 1.1rem;">{scenario['description']}</p>
            <p style="color: {scenario['color']}; margin-top: 15px;"><strong>Dificultad:</strong> {scenario['difficulty']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sistemas
        st.markdown("### 🖥️ Infraestructura a Defender")
        cols = st.columns(3)
        for i, (sys_id, sys_info) in enumerate(scenario['systems'].items()):
            with cols[i % 3]:
                badge = "🔴 CRÍTICO" if sys_info['critical'] else "🟢 Normal"
                st.markdown(f"""
                <div class="system-node">
                    <div style="font-size: 2.5rem;">{sys_info['icon']}</div>
                    <div style="color: #00ffff; font-weight: bold;">{sys_info['name']}</div>
                    <div style="font-size: 0.8rem; color: {'#ff4444' if sys_info['critical'] else '#00ff88'};">{badge}</div>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="guide-box" style="border-color: #ff4444;">
            <h3 style="color: #ff4444;">⚠️ Amenazas Posibles</h3>
        </div>
        """, unsafe_allow_html=True)
        
        for attack_id in scenario['attacks'][:5]:
            attack = ATTACKS.get(attack_id, {})
            st.markdown(f"""
            <div style="background: rgba(255,0,0,0.1); border-left: 3px solid #ff4444; padding: 10px; margin: 8px 0; border-radius: 0 8px 8px 0;">
                <strong style="color: #ff8888;">{attack.get('name', attack_id)}</strong>
                <div style="font-size: 0.8rem; color: #888;">Severidad: {attack.get('severity', 'N/A')}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ Volver", key="back_select", use_container_width=True):
            st.session_state.game_screen = 'scenario_select'
            st.rerun()
    with col2:
        if st.button("🚀 INICIAR MISIÓN", key="start_mission", use_container_width=True, type="primary"):
            start_attack()
            st.session_state.game_screen = 'playing'
            st.rerun()

def render_playing():
    scenario = SCENARIOS[st.session_state.selected_scenario]
    attack = st.session_state.current_attack
    
    # Verificar fin de juego
    if st.session_state.mission_result:
        st.session_state.game_screen = 'result'
        st.rerun()
        return
    
    # Header con stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="stat-box">
            <div style="color: #888; font-size: 0.8rem;">ESCENARIO</div>
            <div style="color: {scenario['color']}; font-weight: bold;">{scenario['icon']} {scenario['name'].split()[1]}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        health_color = '#00ff88' if st.session_state.system_health > 50 else '#ff8800' if st.session_state.system_health > 25 else '#ff0000'
        st.markdown(f"""
        <div class="stat-box">
            <div style="color: #888; font-size: 0.8rem;">SALUD SISTEMA</div>
            <div style="color: {health_color}; font-size: 1.8rem; font-weight: bold;">{st.session_state.system_health}%</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="stat-box">
            <div style="color: #888; font-size: 0.8rem;">TIEMPO</div>
            <div style="color: #00ffff; font-size: 1.8rem; font-weight: bold;">{st.session_state.time_remaining}s</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="stat-box">
            <div style="color: #888; font-size: 0.8rem;">ACCIONES CORRECTAS</div>
            <div style="color: #00ff88; font-size: 1.8rem; font-weight: bold;">{st.session_state.correct_actions}/3</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Barra de salud
    health_color = '#00ff88' if st.session_state.system_health > 50 else '#ff8800' if st.session_state.system_health > 25 else '#ff0000'
    st.markdown(f"""
    <div class="health-bar-container">
        <div class="health-bar" style="width: {st.session_state.system_health}%; background: linear-gradient(90deg, {health_color}, {health_color}88);"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Layout principal
    col_main, col_side = st.columns([2, 1])
    
    with col_main:
        # Alerta de ataque
        st.markdown(f"""
        <div class="attack-alert">
            <h2 style="color: #ff0000; text-align: center; margin: 0;">🚨 {attack['name']}</h2>
            <p style="color: #ffaaaa; text-align: center;">{attack['description']}</p>
            <h4 style="color: #ff8800; margin-top: 20px;">📊 Indicadores de Compromiso (IOCs):</h4>
        </div>
        """, unsafe_allow_html=True)
        
        for indicator in attack['indicators']:
            st.markdown(f'<div class="ioc-box">⚠️ {indicator}</div>', unsafe_allow_html=True)
        
        # Sistemas
        st.markdown("### 🖥️ Estado de Sistemas")
        cols = st.columns(3)
        for i, (sys_id, sys_info) in enumerate(scenario['systems'].items()):
            with cols[i % 3]:
                status = st.session_state.systems_status.get(sys_id, 'online')
                status_class = 'under-attack' if status == 'under_attack' else 'protected' if status == 'protected' else ''
                status_text = '🔴 ATACADO' if status == 'under_attack' else '🟢 PROTEGIDO' if status == 'protected' else '⚪ ONLINE'
                
                st.markdown(f"""
                <div class="system-node {status_class}">
                    <div style="font-size: 2rem;">{sys_info['icon']}</div>
                    <div style="color: #00ffff; font-size: 0.9rem;">{sys_info['name']}</div>
                    <div style="font-size: 0.7rem;">{status_text}</div>
                </div>
                """, unsafe_allow_html=True)
        
        # Panel de acciones
        st.markdown("### 🎮 ACCIONES DE RESPUESTA")
        
        # Botón para mostrar/ocultar guía
        if st.checkbox("📖 Mostrar guía de comandos", value=st.session_state.show_guide):
            st.session_state.show_guide = True
            st.markdown("""
            <div class="guide-box">
                <h4 style="color: #00ffff;">💡 Comandos sugeridos para este ataque:</h4>
            </div>
            """, unsafe_allow_html=True)
            
            for action_id in attack['solutions']['correct']:
                cmd = attack['solutions']['commands'].get(action_id, "")
                desc = attack['solutions']['descriptions'].get(action_id, "")
                st.markdown(f"""
                <div style="margin: 10px 0;">
                    <div style="color: #888; font-size: 0.85rem;">{desc}:</div>
                    <div class="guide-command">{cmd}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.session_state.show_guide = False
        
        # Botones de acción
        st.markdown("#### Acciones Rápidas")
        cols = st.columns(2)
        
        for i, (action_id, desc) in enumerate(attack['solutions']['descriptions'].items()):
            with cols[i % 2]:
                is_correct = action_id in attack['solutions']['correct']
                # Verificar si ya se ejecutó
                already_done = any(a['id'] == action_id for a in st.session_state.actions_taken)
                
                if already_done:
                    st.button(f"✓ {desc}", key=f"action_{action_id}", disabled=True, use_container_width=True)
                else:
                    if st.button(f"▶️ {desc}", key=f"action_{action_id}", use_container_width=True):
                        execute_action(action_id, is_correct)
                        st.rerun()
        
        # Terminal de comandos
        st.markdown("---")
        st.markdown("### ⌨️ Terminal de Comandos")
        
        command_input = st.text_input(
            "Escribe un comando:",
            placeholder="Ejemplo: iptables -A INPUT -s IP -j DROP",
            key="cmd_input",
            label_visibility="collapsed"
        )
        
        if st.button("▶️ EJECUTAR", key="exec_cmd", use_container_width=True):
            if command_input:
                check_command(command_input)
                st.rerun()
    
    with col_side:
        # Log en tiempo real
        st.markdown("### 📜 LOG")
        
        st.markdown('<div class="game-terminal">', unsafe_allow_html=True)
        for log in reversed(st.session_state.game_logs[-12:]):
            color = {'info': '#00ffff', 'success': '#00ff88', 'warning': '#ffaa00', 'error': '#ff4444'}.get(log['type'], '#fff')
            st.markdown(f"""
            <div class="terminal-line">
                <span style="color: #666;">[{log['time']}]</span>
                <span style="color: {color};">{log['message']}</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Acciones ejecutadas
        st.markdown("### ✅ Acciones Ejecutadas")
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
            st.markdown("<p style='color: #666;'>Ninguna acción aún...</p>", unsafe_allow_html=True)
        
        # Abandonar
        st.markdown("---")
        if st.button("🚨 ABANDONAR MISIÓN", key="abandon", use_container_width=True):
            st.session_state.mission_result = 'abandoned'
            st.session_state.game_screen = 'result'
            st.rerun()
    
    # Simular paso del tiempo
    if st.session_state.attack_active:
        time.sleep(0.1)
        
        # Reducir tiempo
        st.session_state.time_remaining = max(0, st.session_state.time_remaining - 1)
        
        # Aplicar daño si no hay suficientes acciones correctas
        if st.session_state.correct_actions < 2:
            damage = attack['damage_rate'] / 10
            st.session_state.system_health = max(0, st.session_state.system_health - damage)
        
        # Verificar condiciones de fin
        if st.session_state.system_health <= 0:
            st.session_state.mission_result = 'defeat'
            st.session_state.attack_active = False
        elif st.session_state.time_remaining <= 0:
            if st.session_state.correct_actions >= 2:
                st.session_state.mission_result = 'victory'
            else:
                st.session_state.mission_result = 'defeat'
            st.session_state.attack_active = False
        
        st.rerun()

def render_result():
    result = st.session_state.mission_result
    attack = st.session_state.current_attack
    scenario = SCENARIOS[st.session_state.selected_scenario]
    
    if result == 'victory':
        score = calculate_score()
        xp = score // 10
        
        st.markdown(f"""
        <div class="result-victory">
            <div style="font-size: 6rem;">🏆</div>
            <h1 style="color: #00ff88; margin: 20px 0;">¡VICTORIA!</h1>
            <p style="color: #aaa; font-size: 1.3rem;">Has neutralizado exitosamente el ataque</p>
            <h3 style="color: #00ffff;">{attack['name']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Actualizar stats
        st.session_state.player['missions'] += 1
        st.session_state.player['scenarios_completed'].add(st.session_state.selected_scenario)
        add_xp(xp)
        
        # Verificar logros
        if st.session_state.player['missions'] == 1:
            unlock_achievement('first_blood')
        
        time_taken = attack['time_limit'] - st.session_state.time_remaining
        if time_taken < 30:
            unlock_achievement('speed_demon')
        
        if st.session_state.system_health == 100:
            unlock_achievement('perfect_defense')
            st.session_state.player['perfect'] += 1
        
        if len(st.session_state.player['scenarios_completed']) == 4:
            unlock_achievement('scenario_master')
        
        # Stats
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("🏆 Puntuación", f"{score:,}")
        with col2:
            st.metric("⭐ XP Ganado", f"+{xp}")
        with col3:
            st.metric("❤️ Salud Final", f"{st.session_state.system_health}%")
        with col4:
            st.metric("⏱️ Tiempo", f"{time_taken}s")
    
    elif result == 'defeat':
        st.markdown(f"""
        <div class="result-defeat">
            <div style="font-size: 6rem;">💀</div>
            <h1 style="color: #ff4444; margin: 20px 0;">MISIÓN FALLIDA</h1>
            <p style="color: #aaa; font-size: 1.3rem;">El sistema ha sido comprometido</p>
            <h3 style="color: #ff8888;">{attack['name']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        add_xp(25)  # XP de consolación
    
    else:  # abandoned
        st.markdown("""
        <div class="result-defeat">
            <div style="font-size: 6rem;">🏃</div>
            <h1 style="color: #888; margin: 20px 0;">MISIÓN ABANDONADA</h1>
        </div>
        """, unsafe_allow_html=True)
    
    # Explicación educativa
    st.markdown("---")
    st.markdown(f"""
    <div class="guide-box">
        <h3 style="color: #00ffff;">🎓 APRENDE DE ESTE ATAQUE</h3>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(attack.get('explanation', 'Sin explicación disponible'))
    
    # Soluciones correctas
    st.markdown("### ✅ Soluciones Óptimas")
    for action_id in attack['solutions']['correct']:
        desc = attack['solutions']['descriptions'].get(action_id, action_id)
        cmd = attack['solutions']['commands'].get(action_id, "")
        st.markdown(f"""
        <div style="margin: 10px 0;">
            <strong style="color: #00ff88;">{desc}</strong>
            <div class="guide-command">{cmd}</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Botones de navegación
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🏠 Menú Principal", key="to_menu", use_container_width=True):
            st.session_state.game_screen = 'menu'
            st.session_state.attack_active = False
            st.rerun()
    
    with col2:
        if st.button("🔄 Repetir Escenario", key="repeat", use_container_width=True):
            st.session_state.game_screen = 'briefing'
            st.session_state.attack_active = False
            st.rerun()
    
    with col3:
        if st.button("➡️ Siguiente Escenario", key="next_scenario", use_container_width=True, type="primary"):
            scenarios = list(SCENARIOS.keys())
            current_idx = scenarios.index(st.session_state.selected_scenario)
            next_idx = (current_idx + 1) % len(scenarios)
            st.session_state.selected_scenario = scenarios[next_idx]
            st.session_state.game_screen = 'briefing'
            st.session_state.attack_active = False
            st.rerun()

def render_tutorial():
    st.markdown('<div class="game-title">📖 TUTORIAL</div>', unsafe_allow_html=True)
    
    tabs = st.tabs(["🎮 Cómo Jugar", "⚔️ Tipos de Ataques", "🛡️ Defensa", "⌨️ Comandos"])
    
    with tabs[0]:
        st.markdown("""
        ### 🎯 Objetivo
        Eres un **Analista de Seguridad** en un SOC. Tu misión es defender infraestructuras contra ciberataques.
        
        ### 🎮 Mecánicas
        1. **Selecciona un escenario** (Banco, Hospital, Gobierno, Empresa)
        2. **Lee el briefing** para entender la infraestructura
        3. **Cuando comience el ataque**, verás indicadores de compromiso (IOCs)
        4. **Usa los botones de acción** o escribe comandos
        5. **Completa 3 acciones correctas** para ganar
        
        ### ❤️ Sistema de Salud
        - Comienzas con **100%** de salud
        - El ataque causa daño constante
        - Acciones correctas restauran salud
        - Si llega a **0%**, pierdes
        
        ### 🏆 Puntuación
        - **Base**: 1,000 puntos
        - **Bonus tiempo**: Más rápido = más puntos
        - **Bonus salud**: Más salud = más puntos
        - **Bonus acciones**: Cada acción correcta = +100
        """)
    
    with tabs[1]:
        st.markdown("### ⚔️ Tipos de Ataques en el Juego")
        
        for attack_id, attack in list(ATTACKS.items())[:8]:
            with st.expander(f"{attack['name']} - Severidad: {attack['severity']}"):
                st.markdown(f"**Descripción:** {attack['description']}")
                st.markdown("**Indicadores típicos:**")
                for ind in attack['indicators'][:3]:
                    st.markdown(f"- {ind}")
    
    with tabs[2]:
        st.markdown("""
        ### 🛡️ Principios de Defensa
        
        #### 1. Contención
        - Aislar sistemas afectados
        - Bloquear IPs maliciosas
        - Deshabilitar cuentas comprometidas
        
        #### 2. Erradicación
        - Terminar procesos maliciosos
        - Eliminar malware
        - Cerrar vulnerabilidades
        
        #### 3. Recuperación
        - Restaurar desde backups
        - Verificar integridad
        - Monitorear actividad
        
        #### 4. Documentación
        - Preservar evidencia
        - Notificar según sea necesario
        - Aprender del incidente
        """)
    
    with tabs[3]:
        st.markdown("### ⌨️ Comandos Comunes")
        
        commands = {
            "Bloquear IP": "iptables -A INPUT -s <IP> -j DROP",
            "Terminar proceso": "taskkill /F /IM <proceso.exe>",
            "Aislar red": "network --isolate --segment <nombre>",
            "Activar WAF": "waf --enable --ruleset <tipo>",
            "Reset contraseña": "ad --force-reset --user <usuario>",
            "Escanear red": "av --scan-network <rango>",
            "Captura forense": "forensics --memory-dump --target <host>"
        }
        
        for desc, cmd in commands.items():
            st.markdown(f"**{desc}:**")
            st.code(cmd, language="bash")
    
    st.markdown("---")
    if st.button("⬅️ Volver al Menú", key="back_from_tutorial", use_container_width=True):
        st.session_state.game_screen = 'menu'
        st.rerun()

# ============================================
# CONTROLADOR PRINCIPAL
# ============================================
def main():
    screen = st.session_state.game_screen
    
    if screen == 'menu':
        render_menu()
    elif screen == 'scenario_select':
        render_scenario_select()
    elif screen == 'briefing':
        render_briefing()
    elif screen == 'playing':
        render_playing()
    elif screen == 'result':
        render_result()
    elif screen == 'tutorial':
        render_tutorial()
    else:
        render_menu()

if __name__ == "__main__":
    main()