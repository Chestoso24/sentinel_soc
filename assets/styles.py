"""
🎮 Game Engine - Motor del Juego SOC DEFENDER
Contiene toda la lógica del juego, ataques, escenarios y mecánicas
"""

import random
import time
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum

# ============================================
# ENUMS Y CONSTANTES
# ============================================

class Severity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class GameState(Enum):
    MENU = "menu"
    SCENARIO_SELECT = "scenario_select"
    BRIEFING = "briefing"
    PLAYING = "playing"
    PAUSED = "paused"
    RESULT = "result"

class ActionResult(Enum):
    CORRECT = "correct"
    PARTIAL = "partial"
    WRONG = "wrong"
    INVALID = "invalid"

# ============================================
# DATA CLASSES
# ============================================

@dataclass
class AttackIndicator:
    """Indicador de Compromiso (IOC)"""
    type: str  # ip, domain, hash, behavior, signature
    value: str
    description: str
    severity: Severity

@dataclass
class DefenseAction:
    """Acción de defensa disponible"""
    id: str
    name: str
    description: str
    command: str
    effectiveness: float  # 0.0 - 1.0
    time_cost: int  # segundos
    is_correct: bool
    category: str  # network, endpoint, identity, forensics

@dataclass
class Attack:
    """Definición de un ataque"""
    id: str
    name: str
    description: str
    severity: Severity
    indicators: List[AttackIndicator]
    target_system: str
    time_limit: int
    damage_rate: float
    correct_actions: List[str]
    all_actions: Dict[str, DefenseAction]
    explanation: str
    prevention_tips: List[str]

@dataclass
class Scenario:
    """Escenario de juego"""
    id: str
    name: str
    description: str
    icon: str
    color: str
    difficulty: str
    systems: Dict[str, dict]
    available_attacks: List[str]
    briefing_text: str
    background_story: str

@dataclass
class PlayerStats:
    """Estadísticas del jugador"""
    name: str = "Analista"
    level: int = 1
    xp: int = 0
    xp_to_next: int = 500
    missions_completed: int = 0
    missions_failed: int = 0
    perfect_missions: int = 0
    total_score: int = 0
    achievements: List[str] = field(default_factory=list)
    commands_used: set = field(default_factory=set)
    scenarios_completed: set = field(default_factory=set)
    attacks_mitigated: Dict[str, int] = field(default_factory=dict)

@dataclass
class GameSession:
    """Sesión de juego activa"""
    scenario: Optional[Scenario] = None
    current_attack: Optional[Attack] = None
    system_health: int = 100
    time_remaining: int = 0
    actions_taken: List[dict] = field(default_factory=list)
    correct_actions_count: int = 0
    game_logs: List[dict] = field(default_factory=list)
    systems_status: Dict[str, str] = field(default_factory=dict)
    started_at: Optional[datetime] = None
    is_active: bool = False

# ============================================
# CLASE PRINCIPAL: GAME ENGINE
# ============================================

class SOCDefenderEngine:
    """Motor principal del juego SOC DEFENDER"""
    
    def __init__(self):
        self.scenarios = self._init_scenarios()
        self.attacks = self._init_attacks()
        self.achievements = self._init_achievements()
        self.player = PlayerStats()
        self.session = GameSession()
        self.state = GameState.MENU
    
    # ==========================================
    # INICIALIZACIÓN DE DATOS
    # ==========================================
    
    def _init_scenarios(self) -> Dict[str, Scenario]:
        """Inicializa los escenarios del juego"""
        return {
            "bank": Scenario(
                id="bank",
                name="🏦 Banco Nacional SecureBank",
                description="Sistema financiero con millones en transacciones diarias. Protege el core banking, la red de ATMs y los datos de clientes.",
                icon="🏦",
                color="#00ff88",
                difficulty="Difícil",
                systems={
                    "core_banking": {"name": "Core Banking", "icon": "🏛️", "critical": True, "health": 100},
                    "atm_network": {"name": "Red de ATMs", "icon": "🏧", "critical": True, "health": 100},
                    "web_portal": {"name": "Portal Web", "icon": "🌐", "critical": False, "health": 100},
                    "database": {"name": "Base de Datos", "icon": "🗄️", "critical": True, "health": 100},
                    "email": {"name": "Email Server", "icon": "📧", "critical": False, "health": 100},
                    "firewall": {"name": "Firewall", "icon": "🛡️", "critical": True, "health": 100}
                },
                available_attacks=["sql_injection", "ddos", "ransomware", "phishing", "credential_stuffing", "brute_force"],
                briefing_text="Como analista SOC del Banco Nacional SecureBank, tu misión es defender los sistemas financieros críticos contra ciberataques sofisticados.",
                background_story="SecureBank procesa más de \$500 millones en transacciones diarias. Un ataque exitoso podría afectar a millones de clientes y causar pérdidas catastróficas."
            ),
            "hospital": Scenario(
                id="hospital",
                name="🏥 Hospital Central de Emergencias",
                description="Centro médico con sistemas de vida críticos. Un ataque aquí puede poner vidas en riesgo.",
                icon="🏥",
                color="#ff4444",
                difficulty="Crítico",
                systems={
                    "medical_records": {"name": "Historiales", "icon": "📋", "critical": True, "health": 100},
                    "life_support": {"name": "Soporte Vital", "icon": "❤️", "critical": True, "health": 100},
                    "pharmacy": {"name": "Farmacia", "icon": "💊", "critical": True, "health": 100},
                    "imaging": {"name": "Imágenes", "icon": "🩻", "critical": False, "health": 100},
                    "admin": {"name": "Admin", "icon": "💼", "critical": False, "health": 100},
                    "iot_medical": {"name": "IoT Médico", "icon": "📡", "critical": True, "health": 100}
                },
                available_attacks=["ransomware", "iot_exploit", "data_exfiltration", "phishing", "insider_threat"],
                briefing_text="El Hospital Central atiende 1,000 pacientes diarios. Los sistemas de soporte vital y registros médicos son críticos para la vida de los pacientes.",
                background_story="En hospitales, los ciberataques pueden ser letales. En 2020, un ataque de ransomware en Alemania causó la primera muerte directamente atribuida a un ciberataque."
            ),
            "government": Scenario(
                id="government",
                name="🏛️ Centro de Datos Gubernamental",
                description="Infraestructura crítica nacional con información clasificada. Máxima seguridad requerida.",
                icon="🏛️",
                color="#4488ff",
                difficulty="Extremo",
                systems={
                    "classified_db": {"name": "BD Clasificada", "icon": "🔒", "critical": True, "health": 100},
                    "citizen_portal": {"name": "Portal Ciudadano", "icon": "👥", "critical": False, "health": 100},
                    "communications": {"name": "Comunicaciones", "icon": "📡", "critical": True, "health": 100},
                    "backup_center": {"name": "Backup Center", "icon": "💾", "critical": True, "health": 100},
                    "vpn_gateway": {"name": "VPN Gateway", "icon": "🔐", "critical": True, "health": 100},
                    "scada": {"name": "SCADA", "icon": "⚙️", "critical": True, "health": 100}
                },
                available_attacks=["apt", "zero_day", "supply_chain", "dns_hijacking", "data_exfiltration"],
                briefing_text="Como parte del equipo de ciberdefensa nacional, proteges infraestructura crítica que afecta a millones de ciudadanos.",
                background_story="Los ataques a infraestructura gubernamental son a menudo patrocinados por estados-nación con recursos ilimitados y motivaciones geopolíticas."
            ),
            "enterprise": Scenario(
                id="enterprise",
                name="🏢 TechCorp International",
                description="Empresa tecnológica con propiedad intelectual valiosa. Protege los secretos comerciales.",
                icon="🏢",
                color="#ff8800",
                difficulty="Medio",
                systems={
                    "dev_servers": {"name": "Dev Servers", "icon": "💻", "critical": True, "health": 100},
                    "hr_system": {"name": "RRHH", "icon": "👔", "critical": False, "health": 100},
                    "cloud_infra": {"name": "Cloud", "icon": "☁️", "critical": True, "health": 100},
                    "crm": {"name": "CRM", "icon": "📊", "critical": False, "health": 100},
                    "wifi": {"name": "WiFi Corp", "icon": "📶", "critical": False, "health": 100},
                    "endpoints": {"name": "Endpoints", "icon": "🖥️", "critical": True, "health": 100}
                },
                available_attacks=["phishing", "brute_force", "malware", "social_engineering", "credential_theft"],
                briefing_text="TechCorp desarrolla tecnología de vanguardia. La propiedad intelectual y el código fuente son el activo más valioso.",
                background_story="Las empresas tecnológicas son blancos constantes de espionaje industrial. Un solo breach puede significar años de I+D robados."
            )
        }
    
    def _init_attacks(self) -> Dict[str, Attack]:
        """Inicializa los ataques disponibles"""
        attacks = {}
        
        # SQL Injection
        attacks["sql_injection"] = Attack(
            id="sql_injection",
            name="💉 SQL Injection",
            description="Atacante inyectando código SQL malicioso en formularios de login del portal bancario.",
            severity=Severity.HIGH,
            indicators=[
                AttackIndicator("signature", "' OR '1'='1' --", "Payload SQLi en campo de usuario", Severity.HIGH),
                AttackIndicator("signature", "UNION SELECT *", "Intento de extracción de datos", Severity.HIGH),
                AttackIndicator("behavior", "Multiple SQL syntax errors", "Errores de sintaxis en logs", Severity.MEDIUM),
                AttackIndicator("behavior", "Access to system tables", "Intento de acceso a tablas del sistema", Severity.CRITICAL)
            ],
            target_system="database",
            time_limit=180,
            damage_rate=15,
            correct_actions=["block_ip", "enable_waf", "isolate_db", "analyze_logs"],
            all_actions={
                "block_ip": DefenseAction("block_ip", "Bloquear IP", "Bloquear IP del atacante en firewall", 
                    "iptables -A INPUT -s 192.168.1.100 -j DROP", 0.9, 5, True, "network"),
                "enable_waf": DefenseAction("enable_waf", "Activar WAF", "Habilitar reglas WAF contra SQLi",
                    "waf --enable --ruleset sql-injection --action block", 0.95, 10, True, "network"),
                "isolate_db": DefenseAction("isolate_db", "Aislar BD", "Aislar servidor de base de datos",
                    "network --isolate database-server --preserve-logs", 0.85, 15, True, "network"),
                "analyze_logs": DefenseAction("analyze_logs", "Analizar Logs", "Revisar logs para más IOCs",
                    "grep -r 'UNION SELECT\\|OR 1=1' /var/log/webapp/", 0.7, 20, True, "forensics"),
                "restart_service": DefenseAction("restart_service", "Reiniciar Servicio", "Reiniciar el servicio web",
                    "systemctl restart nginx", 0.2, 5, False, "endpoint"),
                "notify_users": DefenseAction("notify_users", "Notificar Usuarios", "Enviar alerta a usuarios",
                    "notify --users --message 'maintenance'", 0.1, 10, False, "other")
            },
            explanation="""
**SQL Injection** es una técnica de inyección de código que explota vulnerabilidades en la capa de base de datos de una aplicación.

**Cómo funciona:**
El atacante inserta código SQL malicioso en campos de entrada (login, búsqueda, etc.) que luego es ejecutado por la base de datos.

**Por qué la defensa funciona:**
- **Bloquear IP**: Detiene el ataque inmediato desde esa fuente
- **WAF**: Detecta y bloquea patrones de SQLi automáticamente
- **Aislar BD**: Previene acceso mientras se investiga
- **Análisis de logs**: Identifica el alcance del ataque

**Prevención permanente:**
- Usar Prepared Statements (consultas parametrizadas)
- Validar y sanitizar TODA entrada del usuario
- Principio de mínimo privilegio en la BD
- Escapar caracteres especiales
            """,
            prevention_tips=[
                "Implementar Prepared Statements en todo el código",
                "Usar ORM que maneje el escapado automáticamente",
                "Validar tipos de datos en el backend",
                "Realizar auditorías de código regulares"
            ]
        )
        
        # DDoS
        attacks["ddos"] = Attack(
            id="ddos",
            name="🌊 Ataque DDoS",
            description="Ataque masivo de denegación de servicio desde botnet con 150,000+ IPs comprometidas.",
            severity=Severity.CRITICAL,
            indicators=[
                AttackIndicator("behavior", "Traffic: 50 Gbps", "Tráfico 100x superior al normal", Severity.CRITICAL),
                AttackIndicator("behavior", "150,000+ unique IPs", "Múltiples IPs de origen", Severity.HIGH),
                AttackIndicator("signature", "SYN Flood + HTTP Flood", "Ataque combinado", Severity.CRITICAL),
                AttackIndicator("behavior", "504 Gateway Timeout", "Servicios no responden", Severity.HIGH)
            ],
            target_system="web_portal",
            time_limit=120,
            damage_rate=25,
            correct_actions=["enable_ddos_protection", "rate_limit", "geo_block", "cdn_activate"],
            all_actions={
                "enable_ddos_protection": DefenseAction("enable_ddos_protection", "Protección DDoS", 
                    "Activar mitigación DDoS con scrubbing", 
                    "ddos-protect --enable --threshold 10000 --action scrub", 0.95, 5, True, "network"),
                "rate_limit": DefenseAction("rate_limit", "Rate Limiting", 
                    "Limitar peticiones por segundo por IP",
                    "nginx --rate-limit 100r/s --burst 50 --nodelay", 0.8, 5, True, "network"),
                "geo_block": DefenseAction("geo_block", "Geo-Blocking", 
                    "Bloquear tráfico de países sospechosos",
                    "firewall --geo-block CN,RU,KP --temporary 24h", 0.7, 10, True, "network"),
                "cdn_activate": DefenseAction("cdn_activate", "Activar CDN", 
                    "Activar CDN con modo bajo ataque",
                    "cdn --activate cloudflare --under-attack-mode on", 0.9, 15, True, "network"),
                "increase_bandwidth": DefenseAction("increase_bandwidth", "Aumentar Ancho de Banda", 
                    "Solicitar más ancho de banda al ISP",
                    "isp --request-bandwidth --increase 10x", 0.3, 30, False, "network"),
                "reboot_servers": DefenseAction("reboot_servers", "Reiniciar Servidores", 
                    "Reiniciar todos los servidores web",
                    "for s in web-*; do reboot \$s; done", 0.1, 60, False, "endpoint")
            },
            explanation="""
**DDoS (Distributed Denial of Service)** satura los recursos del servidor con tráfico malicioso desde múltiples fuentes.

**Tipos de ataques DDoS:**
- **Volumétricos**: Inundan el ancho de banda (UDP flood, amplificación)
- **Protocolo**: Explotan debilidades en TCP/IP (SYN flood, Ping of Death)
- **Aplicación**: Agotan recursos del servidor (HTTP flood, Slowloris)

**Por qué la defensa funciona:**
- **Protección DDoS**: Filtra tráfico malicioso en el borde de la red
- **Rate Limiting**: Limita el impacto de cada IP individual
- **Geo-blocking**: Reduce la superficie de ataque bloqueando regiones
- **CDN**: Distribuye la carga y absorbe el tráfico malicioso

**El tiempo es crítico**: Cada segundo de inactividad puede costar miles de dólares.
            """,
            prevention_tips=[
                "Tener un plan de respuesta DDoS documentado",
                "Contratar servicio de mitigación DDoS",
                "Implementar anycast para distribuir tráfico",
                "Mantener capacidad de sobra en infraestructura"
            ]
        )
        
        # Ransomware
        attacks["ransomware"] = Attack(
            id="ransomware",
            name="🔐 Ransomware LockBit 3.0",
            description="Ransomware detectado cifrando archivos en servidores críticos. Nota de rescate exige 10 BTC.",
            severity=Severity.CRITICAL,
            indicators=[
                AttackIndicator("signature", ".lockbit extension", "Archivos cifrados apareciendo", Severity.CRITICAL),
                AttackIndicator("behavior", "crypt0r.exe - 100% CPU", "Proceso malicioso activo", Severity.CRITICAL),
                AttackIndicator("signature", "README_RESTORE.txt", "Nota de rescate en carpetas", Severity.HIGH),
                AttackIndicator("behavior", "C2: 185.220.101.xxx:443", "Conexión a servidor de comando", Severity.HIGH)
            ],
            target_system="core_banking",
            time_limit=90,
            damage_rate=40,
            correct_actions=["isolate_network", "kill_process", "block_c2", "restore_backup"],
            all_actions={
                "isolate_network": DefenseAction("isolate_network", "Aislar Red", 
                    "Desconectar sistemas infectados INMEDIATAMENTE",
                    "network --emergency-disconnect --segment infected", 1.0, 3, True, "network"),
                "kill_process": DefenseAction("kill_process", "Terminar Proceso", 
                    "Matar proceso de cifrado activo",
                    "taskkill /F /IM crypt0r.exe && rm -rf /tmp/.hidden/", 0.9, 5, True, "endpoint"),
                "block_c2": DefenseAction("block_c2", "Bloquear C2", 
                    "Bloquear comunicación con servidor de comando",
                    "firewall --block-outbound 185.220.101.0/24 --log", 0.85, 5, True, "network"),
                "restore_backup": DefenseAction("restore_backup", "Restaurar Backup", 
                    "Restaurar desde backup limpio verificado",
                    "backup --restore --point last-clean --verify-integrity", 0.95, 60, True, "endpoint"),
                "pay_ransom": DefenseAction("pay_ransom", "Pagar Rescate", 
                    "Transferir BTC a la dirección indicada",
                    "bitcoin --send 10 --to bc1q...", 0.0, 120, False, "other"),
                "format_drives": DefenseAction("format_drives", "Formatear Discos", 
                    "Formatear todos los discos afectados",
                    "format /q C: D: E:", 0.2, 30, False, "endpoint")
            },
            explanation="""
**Ransomware** cifra archivos y exige pago para descifrarlos. LockBit es una de las variantes más peligrosas.

**Cadena de ataque típica:**
1. Acceso inicial (phishing, RDP expuesto, vulnerabilidad)
2. Reconocimiento y movimiento lateral
3. Exfiltración de datos (doble extorsión)
4. Despliegue y ejecución del ransomware
5. Nota de rescate y negociación

**Por qué la defensa funciona:**
- **Aislar red**: CRÍTICO - Previene propagación a otros sistemas
- **Terminar proceso**: Detiene el cifrado activo
- **Bloquear C2**: Corta comunicación con atacantes
- **Restaurar backup**: Recupera sin pagar (la única solución real)

**NUNCA pagar el rescate:**
- No garantiza recuperación de datos
- Financia más ataques criminales
- Te marca como "pagador" para futuros ataques
            """,
            prevention_tips=[
                "Backups offline regulares y probados",
                "Segmentación de red estricta",
                "EDR con capacidad de rollback",
                "Capacitación anti-phishing constante"
            ]
        )
        
        # Más ataques pueden agregarse aquí siguiendo el mismo patrón...
        
        return attacks
    
    def _init_achievements(self) -> Dict[str, dict]:
        """Inicializa los logros del juego"""
        return {
            "first_blood": {
                "id": "first_blood",
                "name": "🩸 First Blood",
                "description": "Completa tu primera misión exitosamente",
                "xp": 100,
                "icon": "🩸"
            },
            "speed_demon": {
                "id": "speed_demon",
                "name": "⚡ Speed Demon",
                "description": "Mitiga un ataque en menos de 30 segundos",
                "xp": 250,
                "icon": "⚡"
            },
            "perfect_defense": {
                "id": "perfect_defense",
                "name": "🏆 Defensa Perfecta",
                "description": "Completa una misión sin recibir daño",
                "xp": 500,
                "icon": "🏆"
            },
            "scenario_master": {
                "id": "scenario_master",
                "name": "🎯 Scenario Master",
                "description": "Completa los 4 escenarios diferentes",
                "xp": 1000,
                "icon": "🎯"
            },
            "command_expert": {
                "id": "command_expert",
                "name": "💻 Command Expert",
                "description": "Usa 20 comandos diferentes",
                "xp": 300,
                "icon": "💻"
            },
            "ransomware_killer": {
                "id": "ransomware_killer",
                "name": "🔐 Ransomware Killer",
                "description": "Detén 3 ataques de ransomware",
                "xp": 400,
                "icon": "🔐"
            },
            "night_owl": {
                "id": "night_owl",
                "name": "🦉 Night Owl",
                "description": "Juega 10 misiones",
                "xp": 200,
                "icon": "🦉"
            },
            "untouchable": {
                "id": "untouchable",
                "name": "👻 Untouchable",
                "description": "Mantén salud al 100% en 5 misiones",
                "xp": 750,
                "icon": "👻"
            }
        }
    
    # ==========================================
    # MÉTODOS DE JUEGO
    # ==========================================
    
    def start_game(self, scenario_id: str) -> bool:
        """Inicia una nueva partida"""
        if scenario_id not in self.scenarios:
            return False
        
        scenario = self.scenarios[scenario_id]
        attack_id = random.choice(scenario.available_attacks)
        
        if attack_id not in self.attacks:
            # Fallback a un ataque disponible
            attack_id = list(self.attacks.keys())[0]
        
        attack = self.attacks[attack_id]
        
        self.session = GameSession(
            scenario=scenario,
            current_attack=attack,
            system_health=100,
            time_remaining=attack.time_limit,
            actions_taken=[],
            correct_actions_count=0,
            game_logs=[],
            systems_status={sys_id: "online" for sys_id in scenario.systems.keys()},
            started_at=datetime.now(),
            is_active=True
        )
        
        # Marcar sistema objetivo como atacado
        if attack.target_system in self.session.systems_status:
            self.session.systems_status[attack.target_system] = "under_attack"
        
        self.state = GameState.PLAYING
        self._add_log("🚨 ALERTA DE SEGURIDAD DETECTADA", "critical")
        self._add_log(f"Tipo de ataque: {attack.name}", "warning")
        
        return True
    
    def execute_action(self, action_id: str) -> ActionResult:
        """Ejecuta una acción de defensa"""
        if not self.session.is_active or not self.session.current_attack:
            return ActionResult.INVALID
        
        attack = self.session.current_attack
        
        if action_id not in attack.all_actions:
            return ActionResult.INVALID
        
        action = attack.all_actions[action_id]
        
        # Verificar si ya se ejecutó
        if any(a['id'] == action_id for a in self.session.actions_taken):
            self._add_log(f"⚠️ {action.name} ya fue ejecutado", "warning")
            return ActionResult.INVALID
        
        # Registrar acción
        self.session.actions_taken.append({
            'id': action_id,
            'name': action.name,
            'command': action.command,
            'is_correct': action.is_correct,
            'time': datetime.now().strftime("%H:%M:%S")
        })
        
        # Registrar comando usado
        self.player.commands_used.add(action_id)
        
        # Aplicar efectos
        if action.is_correct:
            self.session.correct_actions_count += 1
            health_gain = int(15 * action.effectiveness)
            self.session.system_health = min(100, self.session.system_health + health_gain)
            self._add_log(f"✅ {action.name} - ¡EFECTIVO! (+{health_gain}% salud)", "success")
            
            # Actualizar estado del sistema objetivo
            if attack.target_system in self.session.systems_status:
                if self.session.correct_actions_count >= 2:
                    self.session.systems_status[attack.target_system] = "protected"
            
            # Verificar victoria
            if self.session.correct_actions_count >= 3:
                self._end_game(victory=True)
            
            return ActionResult.CORRECT
        else:
            damage = 5
            self.session.system_health = max(0, self.session.system_health - damage)
            self._add_log(f"⚠️ {action.name} - Acción subóptima (-{damage}% salud)", "warning")
            
            if self.session.system_health <= 0:
                self._end_game(victory=False)
            
            return ActionResult.WRONG
    
    def check_command(self, command_input: str) -> Tuple[bool, str]:
        """Verifica un comando ingresado manualmente"""
        if not self.session.is_active or not self.session.current_attack:
            return False, "No hay juego activo"
        
        command_lower = command_input.lower().strip()
        attack = self.session.current_attack
        
        for action_id, action in attack.all_actions.items():
            # Verificar coincidencia parcial con el comando
            cmd_parts = action.command.lower().split()[:3]
            if all(part in command_lower for part in cmd_parts if len(part) > 2):
                result = self.execute_action(action_id)
                return result == ActionResult.CORRECT, action.name
        
        self._add_log(f"❓ Comando no reconocido: {command_input[:40]}", "warning")
        return False, "Comando no reconocido"
    
    def update(self, delta_time: float = 1.0) -> dict:
        """Actualiza el estado del juego"""
        if not self.session.is_active:
            return {"active": False}
        
        # Reducir tiempo
        self.session.time_remaining = max(0, self.session.time_remaining - delta_time)
        
        # Aplicar daño del ataque si no hay suficientes defensas
        if self.session.correct_actions_count < 2:
            damage = self.session.current_attack.damage_rate * delta_time / 10
            self.session.system_health = max(0, self.session.system_health - damage)
        
        # Verificar condiciones de fin
        if self.session.system_health <= 0:
            self._end_game(victory=False)
            return {"active": False, "result": "defeat"}
        
        if self.session.time_remaining <= 0:
            if self.session.correct_actions_count >= 2:
                self._end_game(victory=True)
                return {"active": False, "result": "victory"}
            else:
                self._end_game(victory=False)
                return {"active": False, "result": "defeat"}
        
        return {
            "active": True,
            "health": self.session.system_health,
            "time": self.session.time_remaining,
            "correct_actions": self.session.correct_actions_count
        }
    
    def _end_game(self, victory: bool):
        """Finaliza el juego"""
        self.session.is_active = False
        
        if victory:
            score = self._calculate_score()
            xp = score // 10
            
            self.player.missions_completed += 1
            self.player.total_score += score
            self.player.scenarios_completed.add(self.session.scenario.id)
            
            # Registrar ataque mitigado
            attack_type = self.session.current_attack.id
            self.player.attacks_mitigated[attack_type] = self.player.attacks_mitigated.get(attack_type, 0) + 1
            
            # Verificar logros
            self._check_achievements()
            
            # Agregar XP
            self._add_xp(xp)
            
            self._add_log("🎉 ¡ATAQUE NEUTRALIZADO!", "success")
            self.state = GameState.RESULT
        else:
            self.player.missions_failed += 1
            self._add_xp(25)  # XP de consolación
            self._add_log("💀 Sistema comprometido...", "critical")
            self.state = GameState.RESULT
    
    def _calculate_score(self) -> int:
        """Calcula la puntuación final"""
        base = 1000
        
        time_taken = self.session.current_attack.time_limit - self.session.time_remaining
        time_bonus = max(0, (180 - time_taken) * 3)
        
        health_bonus = self.session.system_health * 5
        
        correct_bonus = self.session.correct_actions_count * 100
        
        return int(base + time_bonus + health_bonus + correct_bonus)
    
    def _add_xp(self, amount: int):
        """Agrega experiencia al jugador"""
        self.player.xp += amount
        
        while self.player.xp >= self.player.xp_to_next:
            self.player.xp -= self.player.xp_to_next
            self.player.level += 1
            self.player.xp_to_next = int(self.player.xp_to_next * 1.5)
            self._add_log(f"🎉 ¡NIVEL {self.player.level} ALCANZADO!", "success")
    
    def _check_achievements(self):
        """Verifica y desbloquea logros"""
        # First Blood
        if "first_blood" not in self.player.achievements and self.player.missions_completed == 1:
            self._unlock_achievement("first_blood")
        
        # Speed Demon
        if "speed_demon" not in self.player.achievements:
            time_taken = self.session.current_attack.time_limit - self.session.time_remaining
            if time_taken < 30:
                self._unlock_achievement("speed_demon")
        
        # Perfect Defense
        if "perfect_defense" not in self.player.achievements and self.session.system_health == 100:
            self._unlock_achievement("perfect_defense")
            self.player.perfect_missions += 1
        
        # Scenario Master
        if "scenario_master" not in self.player.achievements and len(self.player.scenarios_completed) >= 4:
            self._unlock_achievement("scenario_master")
        
        # Command Expert
        if "command_expert" not in self.player.achievements and len(self.player.commands_used) >= 20:
            self._unlock_achievement("command_expert")
        
        # Ransomware Killer
        if "ransomware_killer" not in self.player.achievements:
            if self.player.attacks_mitigated.get("ransomware", 0) >= 3:
                self._unlock_achievement("ransomware_killer")
        
        # Night Owl
        if "night_owl" not in self.player.achievements and self.player.missions_completed >= 10:
            self._unlock_achievement("night_owl")
    
    def _unlock_achievement(self, achievement_id: str):
        """Desbloquea un logro"""
        if achievement_id in self.achievements:
            ach = self.achievements[achievement_id]
            self.player.achievements.append(achievement_id)
            self._add_xp(ach['xp'])
            self._add_log(f"🏆 LOGRO DESBLOQUEADO: {ach['name']}", "success")
    
    def _add_log(self, message: str, log_type: str = "info"):
        """Agrega una entrada al log del juego"""
        self.session.game_logs.append({
            'time': datetime.now().strftime("%H:%M:%S"),
            'message': message,
            'type': log_type
        })
        
        # Limitar tamaño del log
        if len(self.session.game_logs) > 50:
            self.session.game_logs = self.session.game_logs[-50:]
    
    # ==========================================
    # MÉTODOS DE CONSULTA
    # ==========================================
    
    def get_scenario(self, scenario_id: str) -> Optional[Scenario]:
        return self.scenarios.get(scenario_id)
    
    def get_all_scenarios(self) -> Dict[str, Scenario]:
        return self.scenarios
    
    def get_attack(self, attack_id: str) -> Optional[Attack]:
        return self.attacks.get(attack_id)
    
    def get_player_stats(self) -> PlayerStats:
        return self.player
    
    def get_session(self) -> GameSession:
        return self.session
    
    def get_game_logs(self) -> List[dict]:
        return self.session.game_logs
    
    def is_game_active(self) -> bool:
        return self.session.is_active


# ============================================
# FUNCIONES DE UTILIDAD
# ============================================

def format_time(seconds: int) -> str:
    """Formatea segundos a MM:SS"""
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"

def get_severity_color(severity: Severity) -> str:
    """Retorna el color asociado a una severidad"""
    colors = {
        Severity.LOW: "#00ff88",
        Severity.MEDIUM: "#ffaa00",
        Severity.HIGH: "#ff6600",
        Severity.CRITICAL: "#ff0000"
    }
    return colors.get(severity, "#ffffff")

def get_severity_icon(severity: Severity) -> str:
    """Retorna el icono asociado a una severidad"""
    icons = {
        Severity.LOW: "🟡",
        Severity.MEDIUM: "🟠",
        Severity.HIGH: "🔴",
        Severity.CRITICAL: "⚫"
    }
    return icons.get(severity, "⚪")