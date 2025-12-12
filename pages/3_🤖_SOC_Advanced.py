"""
🤖 SOC ADVANCED - Centro de Operaciones Avanzado con ML
Sistema completo con Machine Learning, Simulaciones y Visualización 3D
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import json
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import warnings
warnings.filterwarnings('ignore')

# ============================================
# CONFIGURACIÓN DE PÁGINA
# ============================================
st.set_page_config(
    page_title="🤖 SOC Advanced - ML Center",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# ESTILOS CSS
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Share+Tech+Mono&family=Rajdhani:wght@400;600&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 50%, #0d1b2a 100%);
    }
    
    /* TÍTULOS */
    .soc-title {
        font-family: 'Orbitron', monospace;
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(90deg, #00ffff, #00ff88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 30px rgba(0, 255, 255, 0.5);
        margin-bottom: 10px;
    }
    
    .subtitle {
        text-align: center;
        color: #00ffff;
        font-family: 'Share Tech Mono', monospace;
        font-size: 1.1rem;
        letter-spacing: 3px;
        margin-bottom: 30px;
        opacity: 0.8;
    }
    
    /* TARJETAS DE MÉTRICAS */
    .metric-card {
        background: linear-gradient(145deg, rgba(0, 255, 136, 0.1), rgba(0, 255, 136, 0.05));
        border: 2px solid #00ff88;
        border-radius: 15px;
        padding: 25px;
        margin: 10px 0;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.2);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        box-shadow: 0 0 40px rgba(0, 255, 136, 0.4);
        transform: translateY(-5px);
    }
    
    .metric-card h4 {
        color: #00ff88;
        font-family: 'Orbitron', monospace;
        margin-bottom: 10px;
    }
    
    .metric-card p {
        color: #aaa;
        font-family: 'Rajdhani', sans-serif;
    }
    
    /* TARJETAS DE ATAQUE */
    .attack-card {
        background: linear-gradient(145deg, rgba(255, 68, 68, 0.15), rgba(255, 68, 68, 0.05));
        border: 2px solid #ff4444;
        border-radius: 15px;
        padding: 25px;
        margin: 10px 0;
        box-shadow: 0 0 20px rgba(255, 68, 68, 0.2);
    }
    
    .attack-card h4 {
        color: #ff4444;
        font-family: 'Orbitron', monospace;
    }
    
    /* TARJETAS ML */
    .ml-card {
        background: linear-gradient(145deg, rgba(0, 255, 255, 0.1), rgba(0, 255, 255, 0.05));
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 25px;
        margin: 10px 0;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.2);
    }
    
    .ml-card h4 {
        color: #00ffff;
        font-family: 'Orbitron', monospace;
    }
    
    /* ALERTAS */
    .alert-critical {
        background: linear-gradient(90deg, rgba(255, 0, 0, 0.3), rgba(255, 0, 0, 0.1));
        border: 2px solid #ff0000;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        animation: pulse-alert 2s infinite;
    }
    
    @keyframes pulse-alert {
        0%, 100% { box-shadow: 0 0 10px rgba(255, 0, 0, 0.5); }
        50% { box-shadow: 0 0 30px rgba(255, 0, 0, 0.8); }
    }
    
    /* PASOS DE RESPUESTA */
    .response-step {
        background: rgba(0, 255, 136, 0.1);
        border-left: 4px solid #00ff88;
        padding: 12px 18px;
        margin: 8px 0;
        border-radius: 0 10px 10px 0;
        font-family: 'Rajdhani', sans-serif;
        color: #ddd;
        transition: all 0.3s ease;
    }
    
    .response-step:hover {
        background: rgba(0, 255, 136, 0.2);
        padding-left: 25px;
    }
    
    /* TIMELINE */
    .timeline-event {
        padding: 15px 20px;
        margin: 10px 0;
        border-radius: 0 12px 12px 0;
        font-family: 'Share Tech Mono', monospace;
    }
    
    /* TERMINAL */
    .soc-terminal {
        background: #000;
        border: 2px solid #00ff88;
        border-radius: 10px;
        padding: 20px;
        font-family: 'Share Tech Mono', monospace;
        color: #00ff88;
        max-height: 400px;
        overflow-y: auto;
    }
    
    .terminal-line {
        margin: 5px 0;
        font-size: 0.9rem;
    }
    
    /* NODOS DE RED 3D */
    .network-legend {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 20px;
        margin: 20px 0;
        padding: 15px;
        background: rgba(0, 0, 0, 0.3);
        border-radius: 10px;
    }
    
    .legend-item {
        display: flex;
        align-items: center;
        gap: 8px;
        color: #ddd;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.9rem;
    }
    
    .legend-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
    }
    
    /* FORMULARIOS */
    .stTextInput > div > div > input {
        background: rgba(0, 0, 0, 0.5);
        border: 1px solid #00ffff;
        color: #fff;
        font-family: 'Share Tech Mono', monospace;
    }
    
    .stSelectbox > div > div {
        background: rgba(0, 0, 0, 0.5);
        border: 1px solid #00ffff;
    }
    
    /* BOTONES */
    .stButton > button {
        background: linear-gradient(145deg, rgba(0, 255, 255, 0.2), rgba(0, 255, 255, 0.1));
        border: 2px solid #00ffff;
        color: #00ffff;
        font-family: 'Orbitron', monospace;
        font-weight: 600;
        padding: 10px 25px;
        border-radius: 25px;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        background: #00ffff;
        color: #000;
        box-shadow: 0 0 25px rgba(0, 255, 255, 0.5);
    }
    
    /* PROGRESS BAR */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #00ffff, #00ff88);
    }
    
    /* TABS */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid #00ffff;
        border-radius: 10px 10px 0 0;
        color: #00ffff;
        font-family: 'Share Tech Mono', monospace;
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(0, 255, 255, 0.2);
    }
    
    /* EXPANDER */
    .streamlit-expanderHeader {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid #00ffff;
        border-radius: 10px;
        color: #00ffff;
        font-family: 'Share Tech Mono', monospace;
    }
    
    /* DATAFRAME */
    .stDataFrame {
        border: 1px solid #00ffff;
        border-radius: 10px;
    }
    
    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 10, 26, 0.98), rgba(26, 10, 46, 0.98));
        border-right: 2px solid rgba(0, 255, 255, 0.3);
    }
    
    /* HIDE DEFAULTS */
    #MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ============================================
# CLASE: GENERADOR DE DATOS CIBERNÉTICOS
# ============================================
class CyberDataGenerator:
    """Genera datos de ciberseguridad realistas para entrenamiento de ML"""
    
    def __init__(self):
        self.attack_types = {
            'DDoS': {
                'ports': [80, 443, 53, 8080],
                'protocols': ['TCP', 'UDP', 'HTTP'],
                'severity': 'high',
                'bytes_range': (50000, 1000000),
                'packets_range': (1000, 50000)
            },
            'Ransomware': {
                'ports': [445, 139, 3389, 135],
                'protocols': ['TCP', 'SMB', 'RDP'],
                'severity': 'critical',
                'bytes_range': (10000, 100000),
                'packets_range': (100, 5000)
            },
            'SQL_Injection': {
                'ports': [80, 443, 3306, 5432, 1433],
                'protocols': ['TCP', 'HTTP', 'HTTPS'],
                'severity': 'high',
                'bytes_range': (1000, 50000),
                'packets_range': (50, 500)
            },
            'Brute_Force': {
                'ports': [22, 3389, 21, 23, 5900],
                'protocols': ['TCP', 'SSH', 'RDP', 'FTP'],
                'severity': 'medium',
                'bytes_range': (500, 5000),
                'packets_range': (100, 10000)
            },
            'Phishing': {
                'ports': [25, 587, 993, 995, 110],
                'protocols': ['TCP', 'SMTP', 'IMAP', 'POP3'],
                'severity': 'medium',
                'bytes_range': (5000, 50000),
                'packets_range': (10, 100)
            },
            'Malware': {
                'ports': [443, 8080, 4444, 1337, 31337],
                'protocols': ['TCP', 'HTTP', 'HTTPS'],
                'severity': 'critical',
                'bytes_range': (10000, 500000),
                'packets_range': (50, 1000)
            },
            'Port_Scan': {
                'ports': list(range(1, 1024)),
                'protocols': ['TCP', 'UDP'],
                'severity': 'low',
                'bytes_range': (100, 1000),
                'packets_range': (1000, 65535)
            },
            'Data_Exfiltration': {
                'ports': [443, 53, 8443, 993],
                'protocols': ['TCP', 'DNS', 'HTTPS'],
                'severity': 'critical',
                'bytes_range': (100000, 10000000),
                'packets_range': (1000, 50000)
            },
            'Man_in_the_Middle': {
                'ports': [80, 443, 8080],
                'protocols': ['TCP', 'ARP', 'HTTP'],
                'severity': 'high',
                'bytes_range': (1000, 100000),
                'packets_range': (100, 5000)
            },
            'Zero_Day': {
                'ports': [0],  # Puerto desconocido
                'protocols': ['Unknown'],
                'severity': 'critical',
                'bytes_range': (1000, 500000),
                'packets_range': (10, 10000)
            }
        }
        
        self.sectors = ['Healthcare', 'Energy', 'Finance', 'Government', 'Transport', 'Telecom', 'Retail', 'Education']
        self.countries = ['US', 'CN', 'RU', 'BR', 'DE', 'KR', 'JP', 'IN', 'GB', 'FR']
        
    def generate_network_traffic(self, n_samples=10000, attack_ratio=0.15):
        """Genera tráfico de red sintético con ataques"""
        np.random.seed(42)
        
        data = []
        for i in range(n_samples):
            is_attack = np.random.random() < attack_ratio
            
            if is_attack:
                attack_type = np.random.choice(list(self.attack_types.keys()))
                attack_info = self.attack_types[attack_type]
                
                record = {
                    'timestamp': datetime.now() - timedelta(minutes=np.random.randint(0, 10080)),
                    'src_ip': f"{np.random.randint(1,255)}.{np.random.randint(1,255)}.{np.random.randint(1,255)}.{np.random.randint(1,255)}",
                    'dst_ip': f"10.0.{np.random.randint(1,10)}.{np.random.randint(1,255)}",
                    'src_port': np.random.randint(49152, 65535),
                    'dst_port': np.random.choice(attack_info['ports']) if attack_info['ports'][0] != 0 else np.random.randint(1, 65535),
                    'protocol': np.random.choice(attack_info['protocols']),
                    'bytes_sent': np.random.randint(*attack_info['bytes_range']),
                    'bytes_received': np.random.randint(100, 10000),
                    'packets': np.random.randint(*attack_info['packets_range']),
                    'duration': np.random.exponential(30),
                    'flags': np.random.choice(['SYN', 'ACK', 'FIN', 'RST', 'PSH', 'SYN-ACK']),
                    'sector': np.random.choice(self.sectors),
                    'src_country': np.random.choice(self.countries),
                    'attack_type': attack_type,
                    'is_attack': 1,
                    'severity': attack_info['severity'],
                    'failed_logins': np.random.randint(10, 500) if attack_type == 'Brute_Force' else np.random.randint(0, 5),
                    'unique_destinations': np.random.randint(100, 10000) if attack_type == 'Port_Scan' else np.random.randint(1, 10)
                }
            else:
                record = {
                    'timestamp': datetime.now() - timedelta(minutes=np.random.randint(0, 10080)),
                    'src_ip': f"192.168.{np.random.randint(1,255)}.{np.random.randint(1,255)}",
                    'dst_ip': f"10.0.{np.random.randint(1,10)}.{np.random.randint(1,255)}",
                    'src_port': np.random.randint(49152, 65535),
                    'dst_port': np.random.choice([80, 443, 22, 25, 53, 3306, 8080]),
                    'protocol': np.random.choice(['TCP', 'UDP', 'HTTP', 'HTTPS', 'DNS']),
                    'bytes_sent': np.random.randint(100, 10000),
                    'bytes_received': np.random.randint(100, 50000),
                    'packets': np.random.randint(1, 100),
                    'duration': np.random.exponential(5),
                    'flags': np.random.choice(['SYN', 'ACK', 'FIN', 'SYN-ACK']),
                    'sector': np.random.choice(self.sectors),
                    'src_country': np.random.choice(['US', 'DE', 'GB', 'FR', 'JP']),
                    'attack_type': 'Normal',
                    'is_attack': 0,
                    'severity': 'none',
                    'failed_logins': np.random.randint(0, 3),
                    'unique_destinations': np.random.randint(1, 5)
                }
            
            data.append(record)
        
        return pd.DataFrame(data)

# ============================================
# CLASE: MODELOS DE MACHINE LEARNING
# ============================================
class MLSecurityModels:
    """Modelos de ML para detección y clasificación de amenazas"""
    
    def __init__(self):
        self.isolation_forest = None
        self.random_forest = None
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_columns = None
        self.is_trained = False
        
    def prepare_features(self, df):
        """Prepara features para ML"""
        features = df[['bytes_sent', 'bytes_received', 'packets', 'duration', 
                       'dst_port', 'failed_logins', 'unique_destinations']].copy()
        
        # Features derivadas
        features['bytes_ratio'] = features['bytes_sent'] / (features['bytes_received'] + 1)
        features['packets_per_second'] = features['packets'] / (features['duration'] + 0.1)
        features['avg_packet_size'] = features['bytes_sent'] / (features['packets'] + 1)
        features['bytes_per_second'] = features['bytes_sent'] / (features['duration'] + 0.1)
        
        self.feature_columns = features.columns.tolist()
        return features
    
    def train_anomaly_detector(self, df, contamination=0.15):
        """Entrena Isolation Forest para detección de anomalías"""
        features = self.prepare_features(df)
        X_scaled = self.scaler.fit_transform(features)
        
        self.isolation_forest = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=150,
            max_samples='auto',
            n_jobs=-1
        )
        self.isolation_forest.fit(X_scaled)
        
        # Predicciones y scores
        predictions = self.isolation_forest.predict(X_scaled)
        scores = self.isolation_forest.decision_function(X_scaled)
        
        df['anomaly_prediction'] = predictions
        df['anomaly_score'] = scores
        df['is_anomaly'] = (predictions == -1).astype(int)
        
        return df
    
    def train_attack_classifier(self, df):
        """Entrena Random Forest para clasificación de ataques"""
        features = self.prepare_features(df)
        X_scaled = self.scaler.fit_transform(features)
        
        y = self.label_encoder.fit_transform(df['attack_type'])
        
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        self.random_forest = RandomForestClassifier(
            n_estimators=150,
            random_state=42,
            max_depth=15,
            min_samples_split=5,
            n_jobs=-1
        )
        self.random_forest.fit(X_train, y_train)
        
        # Métricas
        y_pred = self.random_forest.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        self.is_trained = True
        
        return {
            'accuracy': accuracy,
            'classes': self.label_encoder.classes_,
            'feature_importance': dict(zip(self.feature_columns, self.random_forest.feature_importances_)),
            'confusion_matrix': confusion_matrix(y_test, y_pred),
            'y_test': y_test,
            'y_pred': y_pred
        }
    
    def predict_threat(self, record):
        """Predice si un registro es una amenaza"""
        if not self.is_trained:
            return None
        
        features = pd.DataFrame([record])
        features = self.prepare_features(features)
        X_scaled = self.scaler.transform(features)
        
        # Predicción de anomalía
        anomaly = self.isolation_forest.predict(X_scaled)[0]
        anomaly_score = self.isolation_forest.decision_function(X_scaled)[0]
        
        # Clasificación de ataque
        attack_type_idx = self.random_forest.predict(X_scaled)[0]
        attack_type = self.label_encoder.inverse_transform([attack_type_idx])[0]
        confidence = max(self.random_forest.predict_proba(X_scaled)[0])
        
        return {
            'is_anomaly': anomaly == -1,
            'anomaly_score': float(anomaly_score),
            'predicted_attack': attack_type,
            'confidence': float(confidence),
            'risk_level': 'Critical' if anomaly == -1 and confidence > 0.8 else 'High' if anomaly == -1 else 'Low'
        }

# ============================================
# CLASE: SIMULADOR DE ATAQUES
# ============================================
class AttackSimulator:
    """Simulador de escenarios de ciberataques para entrenamiento"""
    
    def __init__(self):
        self.scenarios = {
            'DDoS_Healthcare': {
                'name': '🏥 DDoS contra Sistema Hospitalario',
                'description': 'Ataque masivo de denegación de servicio contra la infraestructura de un hospital regional, afectando sistemas críticos de atención médica.',
                'target': 'Sistema de Historia Clínica Electrónica (HCE)',
                'impact': 'Interrupción de servicios médicos, retrasos en emergencias, riesgo para pacientes críticos',
                'attacker_profile': 'Grupo hacktivista / Extorsionadores',
                'difficulty': 'Alto',
                'timeline': [
                    {'time': '00:00', 'event': 'Reconocimiento inicial - Escaneo de red perimetral', 'severity': 'low', 'details': 'Nmap scan detectado desde 185.220.101.x'},
                    {'time': '00:15', 'event': 'Identificación de servicios expuestos', 'severity': 'medium', 'details': 'Puertos 80, 443, 8080 identificados como objetivos'},
                    {'time': '00:30', 'event': 'Inicio de ataque volumétrico', 'severity': 'high', 'details': 'Tráfico incrementa de 500Mbps a 25Gbps'},
                    {'time': '00:35', 'event': 'SYN Flood detectado en puerto 443', 'severity': 'high', 'details': '500,000 conexiones semi-abiertas'},
                    {'time': '00:45', 'event': 'Servidores web saturados - Timeout errors', 'severity': 'critical', 'details': 'HTTP 504 Gateway Timeout en 95% de requests'},
                    {'time': '01:00', 'event': 'Sistema HCE completamente inaccesible', 'severity': 'critical', 'details': 'Personal médico sin acceso a historiales'},
                    {'time': '01:15', 'event': 'Emergencias operando en modo papel', 'severity': 'critical', 'details': 'Protocolos de contingencia activados'},
                ],
                'response_steps': [
                    {'step': '1️⃣ Activar protocolo de incidentes críticos', 'command': 'incident --declare --severity critical --type ddos', 'priority': 'immediate'},
                    {'step': '2️⃣ Notificar equipo de respuesta y dirección', 'command': 'notify --team soc,management,medical-it --priority critical', 'priority': 'immediate'},
                    {'step': '3️⃣ Activar mitigación DDoS en el borde', 'command': 'ddos-protect --enable --mode aggressive --threshold 10000', 'priority': 'immediate'},
                    {'step': '4️⃣ Implementar rate limiting', 'command': 'firewall --rate-limit 100/s --per-ip --action drop', 'priority': 'high'},
                    {'step': '5️⃣ Redirigir tráfico a scrubbing center', 'command': 'cdn --activate --under-attack-mode --provider cloudflare', 'priority': 'high'},
                    {'step': '6️⃣ Activar sistemas de respaldo para emergencias', 'command': 'failover --activate --systems hce,emergencias --mode read-only', 'priority': 'high'},
                    {'step': '7️⃣ Geo-bloquear países origen del ataque', 'command': 'firewall --geo-block CN,RU,KP,IR --duration 24h', 'priority': 'medium'},
                    {'step': '8️⃣ Documentar y preservar evidencia forense', 'command': 'forensics --capture --pcap --netflow --duration 1h', 'priority': 'medium'},
                    {'step': '9️⃣ Notificar a ISP y autoridades', 'command': 'report --isp --cert-nacional --include-iocs', 'priority': 'low'},
                ],
                'attack_path': ['Internet', 'Firewall', 'Load_Balancer', 'Web_Servers', 'HCE_System'],
                'iocs': [
                    'IP: 185.220.101.0/24 (Tor Exit Nodes)',
                    'User-Agent: Mozilla/5.0 (compatible; Googlebot/2.1)',
                    'Patrón: SYN packets sin ACK response',
                    'Rate: >10,000 requests/segundo por IP'
                ]
            },
            'Ransomware_Energy': {
                'name': '⚡ Ransomware en Infraestructura Energética',
                'description': 'Ataque de ransomware sofisticado contra sistemas SCADA de una central eléctrica, con potencial para causar apagones masivos.',
                'target': 'Sistema SCADA de Central Eléctrica',
                'impact': 'Posible interrupción del suministro eléctrico a 500,000 hogares',
                'attacker_profile': 'APT patrocinado por estado-nación',
                'difficulty': 'Crítico',
                'timeline': [
                    {'time': 'Día 1 - 09:00', 'event': 'Email de spear-phishing a ingeniero senior', 'severity': 'low', 'details': 'Documento Word con macro maliciosa'},
                    {'time': 'Día 1 - 09:15', 'event': 'Macro ejecutada - Dropper instalado', 'severity': 'medium', 'details': 'PowerShell descarga payload de C2'},
                    {'time': 'Día 2 - 02:00', 'event': 'Movimiento lateral iniciado', 'severity': 'high', 'details': 'Mimikatz extrae credenciales de dominio'},
                    {'time': 'Día 3 - 14:00', 'event': 'Acceso a red OT obtenido', 'severity': 'critical', 'details': 'Jump host comprometido'},
                    {'time': 'Día 4 - 03:00', 'event': 'Reconocimiento de sistemas SCADA', 'severity': 'critical', 'details': 'Protocolos Modbus/DNP3 identificados'},
                    {'time': 'Día 5 - 00:00', 'event': 'Despliegue de ransomware iniciado', 'severity': 'critical', 'details': 'Cifrado de estaciones de operador'},
                    {'time': 'Día 5 - 00:30', 'event': 'Nota de rescate desplegada', 'severity': 'critical', 'details': '10 BTC demandados en 72 horas'},
                ],
                'response_steps': [
                    {'step': '1️⃣ AISLAR inmediatamente red IT de red OT', 'command': 'network --emergency-disconnect --segment it-ot-bridge', 'priority': 'immediate'},
                    {'step': '2️⃣ Desconectar sistemas infectados (NO apagar)', 'command': 'endpoint --isolate --preserve-memory --targets infected.txt', 'priority': 'immediate'},
                    {'step': '3️⃣ Activar Centro de Control de respaldo', 'command': 'scada --failover --backup-site --verify-integrity', 'priority': 'immediate'},
                    {'step': '4️⃣ Notificar a CERT nacional y reguladores', 'command': 'notify --cert --energy-regulator --fbi-ic3 --priority critical', 'priority': 'high'},
                    {'step': '5️⃣ Captura forense de memoria y discos', 'command': 'forensics --memory-dump --disk-image --chain-custody', 'priority': 'high'},
                    {'step': '6️⃣ Identificar paciente cero y vector', 'command': 'investigate --timeline --email-logs --endpoint-telemetry', 'priority': 'high'},
                    {'step': '7️⃣ NO PAGAR RESCATE - Evaluar backups', 'command': 'backup --verify --last-clean --test-restore', 'priority': 'medium'},
                    {'step': '8️⃣ Restaurar desde backups verificados', 'command': 'restore --from-backup --verify-integrity --staged', 'priority': 'medium'},
                    {'step': '9️⃣ Cambiar TODAS las credenciales', 'command': 'ad --global-password-reset --include-service-accounts', 'priority': 'medium'},
                ],
                'attack_path': ['Phishing_Email', 'Workstation', 'Domain_Controller', 'Jump_Host', 'SCADA_Network', 'HMI_Stations'],
                'iocs': [
                    'Hash: a1b2c3d4e5f6... (Dropper)',
                    'C2: update.microsoft-download.tk',
                    'Proceso: svchost.exe ubicación anómala',
                    'Tarea programada: WindowsUpdate (falsa)',
                    'Extensión cifrada: .lockbit'
                ]
            },
            'DataBreach_Government': {
                'name': '🏛️ Filtración de Datos Gubernamentales',
                'description': 'Exfiltración masiva de datos personales de ciudadanos desde una base de datos de identificación nacional.',
                'target': 'Base de Datos Nacional de Identificación',
                'impact': 'Exposición de datos personales de 50 millones de ciudadanos',
                'attacker_profile': 'APT de espionaje / Cibercriminales organizados',
                'difficulty': 'Extremo',
                'timeline': [
                    {'time': 'Semana 1', 'event': 'Compromiso inicial vía proveedor externo', 'severity': 'medium', 'details': 'Supply chain attack en software de gestión'},
                    {'time': 'Semana 2', 'event': 'Establecimiento de persistencia', 'severity': 'high', 'details': 'Backdoor instalado en servidor de aplicaciones'},
                    {'time': 'Semana 3', 'event': 'Escalación de privilegios', 'severity': 'high', 'details': 'Explotación de CVE en servidor desactualizado'},
                    {'time': 'Semana 4', 'event': 'Acceso a base de datos principal', 'severity': 'critical', 'details': 'Credenciales de DBA comprometidas'},
                    {'time': 'Semana 5-6', 'event': 'Exfiltración lenta de datos', 'severity': 'critical', 'details': '500GB transferidos vía DNS tunneling'},
                    {'time': 'Semana 8', 'event': 'Datos aparecen en dark web', 'severity': 'critical', 'details': 'Venta anunciada en foro underground'},
                ],
                'response_steps': [
                    {'step': '1️⃣ Identificar y revocar credenciales comprometidas', 'command': 'ad --disable-accounts --list compromised.txt --immediate', 'priority': 'immediate'},
                    {'step': '2️⃣ Bloquear exfiltración en progreso', 'command': 'firewall --block-outbound --suspicious-dns --large-transfers', 'priority': 'immediate'},
                    {'step': '3️⃣ Preservar logs y evidencia forense', 'command': 'forensics --preserve --all-logs --database-audit --legal-hold', 'priority': 'immediate'},
                    {'step': '4️⃣ Evaluar alcance de datos expuestos', 'command': 'audit --database --access-logs --identify-affected-records', 'priority': 'high'},
                    {'step': '5️⃣ Notificar a autoridad de protección de datos', 'command': 'notify --data-protection-authority --timeline 72h --preliminary-report', 'priority': 'high'},
                    {'step': '6️⃣ Preparar notificación a ciudadanos afectados', 'command': 'prepare --citizen-notification --include-steps --channels all', 'priority': 'high'},
                    {'step': '7️⃣ Implementar monitoreo de dark web', 'command': 'darkweb --monitor --keywords "national-id,citizen-data"', 'priority': 'medium'},
                    {'step': '8️⃣ Ofrecer protección de identidad a afectados', 'command': 'service --activate --identity-protection --affected-citizens', 'priority': 'medium'},
                ],
                'attack_path': ['Vendor_Network', 'VPN_Gateway', 'App_Server', 'Database_Server', 'Exfil_via_DNS'],
                'iocs': [
                    'DNS queries TXT anómalas a *.data-sync.xyz',
                    'Transferencias >100MB a IPs no categorizadas',
                    'Queries SQL: SELECT * FROM citizens WHERE...',
                    'User-Agent: sqlmap/1.5',
                    'Conexiones nocturnas desde cuentas de servicio'
                ]
            },
            'SCADA_Transport': {
                'name': '🚇 Ataque a Sistema de Control de Metro',
                'description': 'Manipulación maliciosa del sistema de señalización ferroviaria que podría causar accidentes.',
                'target': 'Sistema de Señalización y Control de Trenes',
                'impact': 'Riesgo de colisiones, descarrilamientos, o atrapamiento de pasajeros',
                'attacker_profile': 'Terroristas / APT destructivo',
                'difficulty': 'Crítico',
                'timeline': [
                    {'time': '00:00', 'event': 'Acceso no autorizado a red de mantenimiento', 'severity': 'high', 'details': 'Credenciales de técnico comprometidas'},
                    {'time': '00:20', 'event': 'Exploración de red OT', 'severity': 'high', 'details': 'Escaneo de dispositivos Modbus/TCP'},
                    {'time': '00:40', 'event': 'Identificación de PLCs de señalización', 'severity': 'critical', 'details': 'Siemens S7-1500 identificados'},
                    {'time': '01:00', 'event': 'Inyección de comandos maliciosos', 'severity': 'critical', 'details': 'Modificación de lógica de señales'},
                    {'time': '01:10', 'event': 'Sensores reportan datos falsos', 'severity': 'critical', 'details': 'Posición de trenes incorrecta'},
                    {'time': '01:20', 'event': 'Sistema de señales comprometido', 'severity': 'critical', 'details': 'Señales verdes en conflicto'},
                ],
                'response_steps': [
                    {'step': '1️⃣ PARAR todos los trenes inmediatamente', 'command': 'scada --emergency-stop --all-trains --confirm', 'priority': 'immediate'},
                    {'step': '2️⃣ Cambiar a modo de control manual', 'command': 'control --switch-manual --all-lines --notify-operators', 'priority': 'immediate'},
                    {'step': '3️⃣ Aislar red SCADA de todas las conexiones', 'command': 'network --isolate --scada-segment --air-gap', 'priority': 'immediate'},
                    {'step': '4️⃣ Verificar integridad física de vías y trenes', 'command': 'dispatch --inspection-teams --all-stations --priority critical', 'priority': 'high'},
                    {'step': '5️⃣ Activar protocolo de emergencia de transporte', 'command': 'emergency --activate --public-transport --alternative-routes', 'priority': 'high'},
                    {'step': '6️⃣ Notificar a pasajeros y autoridades', 'command': 'notify --passengers --transport-authority --emergency-services', 'priority': 'high'},
                    {'step': '7️⃣ Análisis forense de PLCs afectados', 'command': 'forensics --plc --capture-logic --compare-baseline', 'priority': 'medium'},
                    {'step': '8️⃣ Restaurar lógica de PLCs desde backup verificado', 'command': 'plc --restore --from-golden-image --verify-checksum', 'priority': 'medium'},
                ],
                'attack_path': ['Maintenance_Network', 'Engineering_Workstation', 'SCADA_Server', 'PLCs', 'Signals'],
                'iocs': [
                    'Conexiones Modbus/TCP desde IPs no autorizadas',
                    'Modificaciones de lógica PLC fuera de ventana de mantenimiento',
                    'Acceso con credenciales de técnico desde ubicación remota',
                    'Tráfico anómalo en puerto 502 (Modbus)'
                ]
            }
        }
    
    def get_scenario(self, scenario_key):
        return self.scenarios.get(scenario_key)
    
    def get_all_scenarios(self):
        return self.scenarios
    
    def simulate_attack_flow(self, scenario_key):
        """Genera flujo de ataque para visualización"""
        scenario = self.scenarios.get(scenario_key)
        if scenario:
            return scenario['timeline']
        return []

# ============================================
# FUNCIÓN: CREAR VISUALIZACIÓN 3D DE RED
# ============================================
def create_3d_network(attack_path=None, highlight_nodes=None):
    """Crea visualización 3D interactiva de la topología de red"""
    
    # Definir nodos de la red
    nodes = {
        'Internet': {'pos': [0, 0, 7], 'type': 'external', 'color': '#ff8800', 'size': 25},
        'Firewall': {'pos': [0, 0, 5.5], 'type': 'security', 'color': '#00ff88', 'size': 22},
        'Load_Balancer': {'pos': [0, 0, 4.5], 'type': 'network', 'color': '#4488ff', 'size': 18},
        'Router_Core': {'pos': [0, 0, 3.5], 'type': 'network', 'color': '#4488ff', 'size': 20},
        'Switch_DMZ': {'pos': [-3, 0, 2.5], 'type': 'network', 'color': '#4488ff', 'size': 16},
        'Switch_Internal': {'pos': [3, 0, 2.5], 'type': 'network', 'color': '#4488ff', 'size': 16},
        'Switch_OT': {'pos': [0, 3, 2.5], 'type': 'network', 'color': '#ff4444', 'size': 16},
        'Web_Servers': {'pos': [-4, -2, 1.5], 'type': 'server', 'color': '#ffaa00', 'size': 18},
        'App_Server': {'pos': [-2, -2, 1.5], 'type': 'server', 'color': '#ffaa00', 'size': 18},
        'Database_Server': {'pos': [-3, -4, 0.5], 'type': 'server', 'color': '#ff4444', 'size': 20},
        'Mail_Server': {'pos': [-4, 2, 1.5], 'type': 'server', 'color': '#ffaa00', 'size': 16},
        'Domain_Controller': {'pos': [2, -2, 1.5], 'type': 'server', 'color': '#ff4444', 'size': 20},
        'File_Server': {'pos': [4, -2, 1.5], 'type': 'server', 'color': '#ffaa00', 'size': 16},
        'Workstations': {'pos': [3, 2, 0.5], 'type': 'endpoint', 'color': '#888888', 'size': 14},
        'VPN_Gateway': {'pos': [5, 0, 2.5], 'type': 'security', 'color': '#00ff88', 'size': 18},
        'SCADA_Server': {'pos': [0, 4, 1.5], 'type': 'ot', 'color': '#ff4444', 'size': 20},
        'PLCs': {'pos': [-1, 5, 0.5], 'type': 'ot', 'color': '#ff4444', 'size': 16},
        'HMI_Stations': {'pos': [1, 5, 0.5], 'type': 'ot', 'color': '#ff4444', 'size': 16},
        'IoT_Sensors': {'pos': [0, 6, 0], 'type': 'iot', 'color': '#aa44ff', 'size': 14},
        'Backup_Server': {'pos': [5, -3, 0.5], 'type': 'server', 'color': '#00ff88', 'size': 16},
        'Cloud_Gateway': {'pos': [-5, 0, 3], 'type': 'cloud', 'color': '#00ffff', 'size': 18},
    }
    
    # Definir conexiones
    edges = [
        ('Internet', 'Firewall'),
        ('Firewall', 'Load_Balancer'),
        ('Load_Balancer', 'Router_Core'),
        ('Router_Core', 'Switch_DMZ'),
        ('Router_Core', 'Switch_Internal'),
        ('Router_Core', 'Switch_OT'),
        ('Router_Core', 'VPN_Gateway'),
        ('Router_Core', 'Cloud_Gateway'),
        ('Switch_DMZ', 'Web_Servers'),
        ('Switch_DMZ', 'App_Server'),
        ('Switch_DMZ', 'Mail_Server'),
        ('App_Server', 'Database_Server'),
        ('Switch_Internal', 'Domain_Controller'),
        ('Switch_Internal', 'File_Server'),
        ('Switch_Internal', 'Workstations'),
        ('Switch_Internal', 'Backup_Server'),
        ('Switch_OT', 'SCADA_Server'),
        ('SCADA_Server', 'PLCs'),
        ('SCADA_Server', 'HMI_Stations'),
        ('PLCs', 'IoT_Sensors'),
    ]
    
    # Crear traces para nodos
    node_traces = []
    for name, info in nodes.items():
        is_highlighted = highlight_nodes and name in highlight_nodes
        is_in_path = attack_path and name in attack_path
        
        # Determinar color y tamaño
        color = '#ff0000' if is_in_path else info['color']
        size = info['size'] * 1.5 if is_highlighted or is_in_path else info['size']
        symbol = 'diamond' if is_in_path else 'circle'
        
        node_traces.append(go.Scatter3d(
            x=[info['pos'][0]],
            y=[info['pos'][1]],
            z=[info['pos'][2]],
            mode='markers+text',
            marker=dict(
                size=size,
                color=color,
                symbol=symbol,
                line=dict(width=2, color='white'),
                opacity=1 if is_in_path else 0.8
            ),
            text=[name.replace('_', ' ')],
            textposition='top center',
            textfont=dict(size=10, color='white'),
            name=name,
            hoverinfo='text',
            hovertext=f"<b>{name}</b><br>Type: {info['type']}<br>Status: {'COMPROMISED' if is_in_path else 'Normal'}"
        ))
    
    # Crear traces para conexiones normales
    edge_x, edge_y, edge_z = [], [], []
    for edge in edges:
        if edge[0] in nodes and edge[1] in nodes:
            x0, y0, z0 = nodes[edge[0]]['pos']
            x1, y1, z1 = nodes[edge[1]]['pos']
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
            edge_z.extend([z0, z1, None])
    
    edge_trace = go.Scatter3d(
        x=edge_x, y=edge_y, z=edge_z,
        mode='lines',
        line=dict(color='rgba(0, 255, 136, 0.4)', width=3),
        hoverinfo='none',
        name='Network Connections'
    )
    
    # Crear trace para ruta de ataque si existe
    attack_traces = []
    if attack_path and len(attack_path) > 1:
        ax, ay, az = [], [], []
        for node in attack_path:
            if node in nodes:
                ax.append(nodes[node]['pos'][0])
                ay.append(nodes[node]['pos'][1])
                az.append(nodes[node]['pos'][2])
        
        if ax:  # Solo si hay puntos válidos
            attack_traces.append(go.Scatter3d(
                x=ax, y=ay, z=az,
                mode='lines+markers',
                line=dict(color='#ff0000', width=8, dash='dash'),
                marker=dict(size=12, color='#ff0000', symbol='diamond'),
                name='🚨 Attack Path',
                hoverinfo='text',
                hovertext='Attack Vector'
            ))
    
    # Crear figura
    fig = go.Figure(data=[edge_trace] + node_traces + attack_traces)
    
    fig.update_layout(
        scene=dict(
            xaxis=dict(showgrid=False, showticklabels=False, title='', showbackground=False),
            yaxis=dict(showgrid=False, showticklabels=False, title='', showbackground=False),
            zaxis=dict(showgrid=False, showticklabels=False, title='', showbackground=False),
            bgcolor='rgba(0,0,0,0)',
            camera=dict(
                eye=dict(x=1.8, y=1.8, z=1.2),
                up=dict(x=0, y=0, z=1)
            )
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=True,
        legend=dict(
            bgcolor='rgba(0,0,0,0.7)',
            bordercolor='#00ffff',
            borderwidth=1,
            font=dict(color='white', size=10),
            x=0.02,
            y=0.98
        ),
        height=700
    )
    
    return fig

# ============================================
# INICIALIZACIÓN DEL ESTADO
# ============================================
def init_session_state():
    if 'soc_data' not in st.session_state:
        generator = CyberDataGenerator()
        st.session_state.soc_data = generator.generate_network_traffic(15000)
        st.session_state.ml_models = MLSecurityModels()
        st.session_state.attack_simulator = AttackSimulator()
        st.session_state.models_trained = False
        st.session_state.active_simulation = None
        st.session_state.training_results = None

init_session_state()

# ============================================
# INTERFAZ PRINCIPAL
# ============================================

# Header
st.markdown("""
<div class="soc-title">🤖 SOC ADVANCED</div>
<div class="subtitle">Centro de Operaciones con Machine Learning</div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("## 🎛️ Panel de Control")

menu = st.sidebar.selectbox(
    "Seleccionar Módulo",
    [
        "📊 Dashboard Principal",
        "🤖 Machine Learning",
        "🎮 Simulador de Ataques",
        "🌐 Topología de Red 3D",
        "📈 Análisis de Datos",
        "📋 Centro de Respuesta"
    ]
)

st.sidebar.markdown("---")

# Estado del sistema
st.sidebar.markdown("### 📡 Estado del Sistema")
col1, col2 = st.sidebar.columns(2)
with col1:
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 10px; background: rgba(0,255,136,0.1); border-radius: 10px; border: 1px solid #00ff88;">
        <div style="color: #00ff88; font-size: 1.2rem;">●</div>
        <div style="color: #888; font-size: 0.7rem;">ONLINE</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    ml_status = "🟢 TRAINED" if st.session_state.models_trained else "🟡 PENDING"
    st.sidebar.markdown(f"""
    <div style="text-align: center; padding: 10px; background: rgba(0,255,255,0.1); border-radius: 10px; border: 1px solid #00ffff;">
        <div style="color: #00ffff; font-size: 0.9rem;">{ml_status}</div>
        <div style="color: #888; font-size: 0.7rem;">ML MODEL</div>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("---")

# Botón para volver
if st.sidebar.button("⬅️ Menú Principal", use_container_width=True):
    st.switch_page("app.py")

# ============================================
# MÓDULO: DASHBOARD PRINCIPAL
# ============================================
if menu == "📊 Dashboard Principal":
    st.markdown("### 📊 Dashboard en Tiempo Real")
    
    df = st.session_state.soc_data
    
    # Métricas principales
    col1, col2, col3, col4 = st.columns(4)
    
    total_events = len(df)
    total_attacks = df['is_attack'].sum()
    attack_rate = (total_attacks / total_events) * 100
    critical_attacks = len(df[df['severity'] == 'critical'])
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h4>📊 Total Eventos</h4>
            <div style="font-size: 2.5rem; color: white; font-weight: bold;">{total_events:,}</div>
            <p>Últimas 24 horas</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="attack-card">
            <h4>🚨 Amenazas</h4>
            <div style="font-size: 2.5rem; color: white; font-weight: bold;">{total_attacks:,}</div>
            <p>{attack_rate:.1f}% del tráfico</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h4>⚠️ Críticos</h4>
            <div style="font-size: 2.5rem; color: #ff4444; font-weight: bold;">{critical_attacks}</div>
            <p>Requieren atención inmediata</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        avg_severity = df[df['is_attack'] == 1]['severity'].value_counts(normalize=True).get('critical', 0) * 100
        st.markdown(f"""
        <div class="ml-card">
            <h4>🎯 Riesgo</h4>
            <div style="font-size: 2.5rem; color: white; font-weight: bold;">{avg_severity:.0f}%</div>
            <p>Nivel de amenaza global</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribución de ataques
        attack_counts = df[df['is_attack'] == 1]['attack_type'].value_counts()
        fig_attacks = px.pie(
            values=attack_counts.values,
            names=attack_counts.index,
            title='Distribución de Tipos de Ataque',
            color_discrete_sequence=px.colors.sequential.Reds_r,
            hole=0.4
        )
        fig_attacks.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            title_font_color='#00ffff'
        )
        st.plotly_chart(fig_attacks, use_container_width=True)
    
    with col2:
        # Ataques por sector
        sector_attacks = df[df['is_attack'] == 1].groupby('sector').size().reset_index(name='count')
        fig_sector = px.bar(
            sector_attacks,
            x='sector',
            y='count',
            title='Ataques por Sector',
            color='count',
            color_continuous_scale='Reds'
        )
        fig_sector.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            title_font_color='#00ffff',
            xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
        )
        st.plotly_chart(fig_sector, use_container_width=True)
    
    # Timeline de ataques recientes
    st.markdown("### 📅 Actividad Reciente")
    
    recent = df.sort_values('timestamp', ascending=False).head(15)
    
    for _, row in recent.iterrows():
        if row['is_attack'] == 1:
            severity_colors = {'low': '#ffaa00', 'medium': '#ff8800', 'high': '#ff4444', 'critical': '#ff0000'}
            severity_icons = {'low': '🟡', 'medium': '🟠', 'high': '🔴', 'critical': '⚫'}
            color = severity_colors.get(row['severity'], '#888')
            icon = severity_icons.get(row['severity'], '⚪')
            
            st.markdown(f"""
            <div class="timeline-event" style="background: linear-gradient(90deg, {color}22, transparent); border-left: 4px solid {color};">
                <strong style="color: {color};">{icon} {row['attack_type']}</strong>
                <span style="color: #888; margin-left: 20px;">{row['src_ip']} → {row['dst_ip']}:{row['dst_port']}</span>
                <span style="color: #666; float: right;">{row['timestamp'].strftime('%H:%M:%S')}</span>
            </div>
            """, unsafe_allow_html=True)

# ============================================
# MÓDULO: MACHINE LEARNING
# ============================================
elif menu == "🤖 Machine Learning":
    st.markdown("### 🤖 Centro de Machine Learning")
    
    # Descripción de modelos
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="ml-card">
            <h4>🔍 Isolation Forest</h4>
            <p><strong>Tipo:</strong> Detección de anomalías no supervisada</p>
            <ul style="color: #ddd;">
                <li>Detecta comportamientos inusuales sin etiquetas</li>
                <li>Ideal para amenazas desconocidas (zero-day)</li>
                <li>Basado en el principio de aislamiento</li>
                <li>Resistente a ruido en los datos</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h4>🎯 Random Forest Classifier</h4>
            <p><strong>Tipo:</strong> Clasificación supervisada</p>
            <ul style="color: #ddd;">
                <li>Clasifica tipos de ataque conocidos</li>
                <li>Alta precisión con datos etiquetados</li>
                <li>Proporciona importancia de features</li>
                <li>Robusto ante overfitting</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Entrenamiento
    st.markdown("### 🚀 Entrenar Modelos")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        contamination = st.slider(
            "Ratio de contaminación (% esperado de ataques)",
            min_value=0.05,
            max_value=0.30,
            value=0.15,
            step=0.01,
            help="Porcentaje esperado de tráfico malicioso en los datos"
        )
    
    with col2:
        train_button = st.button("🚀 ENTRENAR MODELOS", type="primary", use_container_width=True)
    
    if train_button:
        with st.spinner("Entrenando modelos de Machine Learning..."):
            progress = st.progress(0)
            status = st.empty()
            
            # Paso 1: Preparar datos
            status.text("📊 Preparando datos...")
            progress.progress(10)
            time.sleep(0.5)
            
            # Paso 2: Entrenar Isolation Forest
            status.text("🔍 Entrenando Isolation Forest...")
            progress.progress(30)
            st.session_state.soc_data = st.session_state.ml_models.train_anomaly_detector(
                st.session_state.soc_data, contamination
            )
            time.sleep(0.5)
            progress.progress(50)
            
            # Paso 3: Entrenar Random Forest
            status.text("🎯 Entrenando Random Forest Classifier...")
            progress.progress(70)
            results = st.session_state.ml_models.train_attack_classifier(st.session_state.soc_data)
            st.session_state.training_results = results
            time.sleep(0.5)
            progress.progress(90)
            
            # Finalizar
            status.text("✅ Entrenamiento completado!")
            progress.progress(100)
            st.session_state.models_trained = True
            
            time.sleep(0.5)
            st.success(f"✅ Modelos entrenados exitosamente! Precisión: {results['accuracy']:.2%}")
            st.balloons()
    
    # Resultados del entrenamiento
    if st.session_state.models_trained and st.session_state.training_results:
        st.markdown("---")
        st.markdown("### 📊 Resultados del Entrenamiento")
        
        results = st.session_state.training_results
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("🎯 Precisión del Clasificador", f"{results['accuracy']:.2%}")
        
        with col2:
            anomalies = st.session_state.soc_data['is_anomaly'].sum() if 'is_anomaly' in st.session_state.soc_data.columns else 0
            st.metric("🔍 Anomalías Detectadas", f"{anomalies:,}")
        
        with col3:
            st.metric("📚 Clases de Ataque", len(results['classes']))
        
        # Importancia de features
        st.markdown("#### 📈 Importancia de Features")
        
        importance_df = pd.DataFrame({
            'Feature': list(results['feature_importance'].keys()),
            'Importance': list(results['feature_importance'].values())
        }).sort_values('Importance', ascending=True)
        
        fig_importance = px.bar(
            importance_df,
            x='Importance',
            y='Feature',
            orientation='h',
            title='Importancia de Características para Clasificación',
            color='Importance',
            color_continuous_scale='Viridis'
        )
        fig_importance.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
        )
        st.plotly_chart(fig_importance, use_container_width=True)
        
        # Distribución de scores de anomalía
        if 'anomaly_score' in st.session_state.soc_data.columns:
            st.markdown("#### 🔍 Distribución de Scores de Anomalía")
            
            fig_scores = px.histogram(
                st.session_state.soc_data,
                x='anomaly_score',
                color='is_attack',
                nbins=50,
                title='Distribución de Anomaly Score (Isolation Forest)',
                color_discrete_map={0: '#00ff88', 1: '#ff4444'},
                labels={'is_attack': 'Es Ataque'}
            )
            fig_scores.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
            )
            st.plotly_chart(fig_scores, use_container_width=True)
    
    # Predicción en tiempo real
    st.markdown("---")
    st.markdown("### 🎯 Predicción en Tiempo Real")
    
    if st.session_state.models_trained:
        st.markdown("Ingresa datos de un evento de red para analizarlo:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            bytes_sent = st.number_input("Bytes Enviados", min_value=0, value=5000, step=100)
            packets = st.number_input("Paquetes", min_value=1, value=100)
            failed_logins = st.number_input("Logins Fallidos", min_value=0, value=0)
        
        with col2:
            bytes_received = st.number_input("Bytes Recibidos", min_value=0, value=1000, step=100)
            duration = st.number_input("Duración (seg)", min_value=0.1, value=5.0, step=0.1)
            unique_dest = st.number_input("Destinos Únicos", min_value=1, value=1)
        
        with col3:
            dst_port = st.number_input("Puerto Destino", min_value=1, max_value=65535, value=443)
        
        if st.button("🔮 ANALIZAR EVENTO", use_container_width=True):
            record = {
                'bytes_sent': bytes_sent,
                'bytes_received': bytes_received,
                'packets': packets,
                'duration': duration,
                'dst_port': dst_port,
                'failed_logins': failed_logins,
                'unique_destinations': unique_dest
            }
            
            result = st.session_state.ml_models.predict_threat(record)
            
            if result:
                if result['is_anomaly']:
                    st.markdown(f"""
                    <div class="alert-critical">
                        <h3 style="color: #ff4444; margin: 0;">⚠️ ANOMALÍA DETECTADA</h3>
                        <p style="color: white; margin-top: 10px;">
                            <strong>Tipo de Ataque Predicho:</strong> {result['predicted_attack']}<br>
                            <strong>Confianza:</strong> {result['confidence']:.2%}<br>
                            <strong>Score de Anomalía:</strong> {result['anomaly_score']:.4f}<br>
                            <strong>Nivel de Riesgo:</strong> <span style="color: #ff0000;">{result['risk_level']}</span>
                        </p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="metric-card">
                        <h3 style="color: #00ff88; margin: 0;">✅ Tráfico Normal</h3>
                        <p style="color: white; margin-top: 10px;">
                            <strong>Clasificación:</strong> {result['predicted_attack']}<br>
                            <strong>Score de Anomalía:</strong> {result['anomaly_score']:.4f}<br>
                            <strong>Nivel de Riesgo:</strong> <span style="color: #00ff88;">{result['risk_level']}</span>
                        </p>
                    </div>
                    """, unsafe_allow_html=True)
    else:
        st.warning("⚠️ Primero debes entrenar los modelos de ML")

# ============================================
# MÓDULO: SIMULADOR DE ATAQUES
# ============================================
elif menu == "🎮 Simulador de Ataques":
    st.markdown("### 🎮 Simulador de Escenarios de Ciberataque")
    
    st.markdown("""
    <div class="ml-card">
        <p style="color: #ddd;">
        Selecciona un escenario para simular un ciberataque en un entorno controlado.
        Esto permite entrenar al personal en respuesta a incidentes reales.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    simulator = st.session_state.attack_simulator
    scenarios = simulator.get_all_scenarios()
    
    # Selector de escenario
    scenario_options = {key: val['name'] for key, val in scenarios.items()}
    
    selected = st.selectbox(
        "Seleccionar Escenario de Ataque",
        list(scenario_options.keys()),
        format_func=lambda x: scenario_options[x]
    )
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🚀 INICIAR SIMULACIÓN", type="primary", use_container_width=True):
            st.session_state.active_simulation = selected
    
    # Mostrar simulación activa
    if st.session_state.active_simulation:
        scenario = simulator.get_scenario(st.session_state.active_simulation)
        
        st.markdown("---")
        
        # Alerta de ataque
        st.markdown(f"""
        <div class="alert-critical">
            <h2 style="color: #ff0000; margin: 0; text-align: center;">🚨 ALERTA: {scenario['name']}</h2>
            <div style="display: flex; justify-content: space-around; margin-top: 20px; flex-wrap: wrap;">
                <div><strong style="color: #ff8888;">Objetivo:</strong> <span style="color: white;">{scenario['target']}</span></div>
                <div><strong style="color: #ff8888;">Dificultad:</strong> <span style="color: white;">{scenario['difficulty']}</span></div>
                <div><strong style="color: #ff8888;">Atacante:</strong> <span style="color: white;">{scenario['attacker_profile']}</span></div>
            </div>
            <p style="color: #ffaaaa; text-align: center; margin-top: 15px;">
                <strong>Impacto Potencial:</strong> {scenario['impact']}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # IOCs
        st.markdown("### 🔍 Indicadores de Compromiso (IOCs)")
        cols = st.columns(2)
        for i, ioc in enumerate(scenario.get('iocs', [])):
            with cols[i % 2]:
                st.markdown(f"""
                <div style="background: rgba(255,0,0,0.1); border-left: 3px solid #ff4444; padding: 10px 15px; margin: 5px 0; border-radius: 0 8px 8px 0;">
                    <code style="color: #ff8888;">{ioc}</code>
                </div>
                """, unsafe_allow_html=True)
        
        # Timeline del ataque
        st.markdown("### ⏱️ Timeline del Ataque")
        
        for event in scenario['timeline']:
            severity_colors = {
                'low': '#00ff88',
                'medium': '#ffaa00',
                'high': '#ff6600',
                'critical': '#ff0000'
            }
            color = severity_colors.get(event['severity'], '#ffffff')
            
            st.markdown(f"""
            <div class="timeline-event" style="background: linear-gradient(90deg, {color}22, transparent); border-left: 4px solid {color};">
                <strong style="color: {color};">[{event['time']}]</strong>
                <span style="color: white; margin-left: 15px;">{event['event']}</span>
                <span style="color: {color}; float: right; text-transform: uppercase; font-size: 0.8rem;">● {event['severity']}</span>
                <div style="color: #888; font-size: 0.85rem; margin-top: 5px; margin-left: 80px;">{event.get('details', '')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Pasos de respuesta
        st.markdown("### 📋 Protocolo de Respuesta")
        
        for step_info in scenario['response_steps']:
            priority_colors = {'immediate': '#ff0000', 'high': '#ff8800', 'medium': '#ffaa00', 'low': '#00ff88'}
            color = priority_colors.get(step_info['priority'], '#00ffff')
            
            st.markdown(f"""
            <div class="response-step" style="border-color: {color};">
                <strong style="color: white;">{step_info['step']}</strong>
                <div style="background: #000; padding: 8px 12px; border-radius: 5px; margin-top: 8px; font-family: monospace;">
                    <code style="color: #00ff88;">{step_info['command']}</code>
                </div>
                <span style="color: {color}; font-size: 0.8rem; text-transform: uppercase;">Prioridad: {step_info['priority']}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Visualización 3D
        st.markdown("### 🌐 Ruta de Ataque en la Red")
        
        attack_path = scenario.get('attack_path', [])
        fig_3d = create_3d_network(attack_path=attack_path)
        st.plotly_chart(fig_3d, use_container_width=True)
        
        # Leyenda
        st.markdown("""
        <div class="network-legend">
            <div class="legend-item"><div class="legend-dot" style="background: #ff0000;"></div> Nodos Comprometidos</div>
            <div class="legend-item"><div class="legend-dot" style="background: #00ff88;"></div> Seguridad</div>
            <div class="legend-item"><div class="legend-dot" style="background: #4488ff;"></div> Red</div>
            <div class="legend-item"><div class="legend-dot" style="background: #ffaa00;"></div> Servidores</div>
            <div class="legend-item"><div class="legend-dot" style="background: #ff4444;"></div> Sistemas Críticos</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Botón para reiniciar
        if st.button("🔄 Reiniciar Simulación", use_container_width=True):
            st.session_state.active_simulation = None
            st.rerun()

# ============================================
# MÓDULO: TOPOLOGÍA DE RED 3D
# ============================================
elif menu == "🌐 Topología de Red 3D":
    st.markdown("### 🌐 Topología de Red 3D Interactiva")
    
    st.markdown("""
    <div class="ml-card">
        <p style="color: #ddd;">
        Visualización holográfica de la infraestructura de red empresarial.
        Interactúa con el modelo 3D usando el mouse para rotar, hacer zoom y explorar.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Opciones
    col1, col2, col3 = st.columns(3)
    
    with col1:
        show_attacks = st.checkbox("🔴 Mostrar ataques activos", value=False)
    
    with col2:
        highlight_critical = st.checkbox("⚠️ Resaltar sistemas críticos", value=True)
    
    with col3:
        selected_path = st.selectbox(
            "Simular ruta de ataque",
            ["Ninguna", "DDoS", "Ransomware", "Data Breach", "SCADA"]
        )
    
    # Determinar ruta de ataque
    attack_paths = {
        "Ninguna": None,
        "DDoS": ['Internet', 'Firewall', 'Load_Balancer', 'Web_Servers'],
        "Ransomware": ['Internet', 'Firewall', 'Router_Core', 'Switch_Internal', 'Workstations', 'Domain_Controller', 'File_Server'],
        "Data Breach": ['VPN_Gateway', 'Router_Core', 'Switch_Internal', 'Domain_Controller', 'Database_Server'],
        "SCADA": ['Internet', 'Firewall', 'Router_Core', 'Switch_OT', 'SCADA_Server', 'PLCs', 'IoT_Sensors']
    }
    
    attack_path = attack_paths.get(selected_path)
    highlight = ['Database_Server', 'Domain_Controller', 'SCADA_Server', 'PLCs'] if highlight_critical else None
    
    # Crear y mostrar visualización
    fig_3d = create_3d_network(attack_path=attack_path, highlight_nodes=highlight)
    st.plotly_chart(fig_3d, use_container_width=True)
    
    # Leyenda detallada
    st.markdown("### 📖 Leyenda de Componentes")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **🟢 Dispositivos de Seguridad**
        - Firewall
        - VPN Gateway
        - Backup Server
        
        **🔵 Equipos de Red**
        - Routers
        - Switches
        - Load Balancer
        """)
    
    with col2:
        st.markdown("""
        **🟠 Servidores**
        - Web Servers
        - Application Server
        - Mail Server
        - File Server
        
        **⚫ Endpoints**
        - Workstations
        """)
    
    with col3:
        st.markdown("""
        **🔴 Sistemas Críticos**
        - Database Server
        - Domain Controller
        - SCADA Server
        - PLCs
        
        **🟣 IoT**
        - Sensores
        """)

# ============================================
# MÓDULO: ANÁLISIS DE DATOS
# ============================================
elif menu == "📈 Análisis de Datos":
    st.markdown("### 📈 Análisis Avanzado de Datos")
    
    df = st.session_state.soc_data
    
    # Filtros en sidebar
    st.sidebar.markdown("### 🔧 Filtros de Datos")
    
    selected_sectors = st.sidebar.multiselect(
        "Sectores",
        df['sector'].unique(),
        default=list(df['sector'].unique())
    )
    
    selected_attacks = st.sidebar.multiselect(
        "Tipos de Ataque",
        df['attack_type'].unique(),
        default=list(df['attack_type'].unique())
    )
    
    selected_severity = st.sidebar.multiselect(
        "Severidad",
        df['severity'].unique(),
        default=list(df['severity'].unique())
    )
    
    # Filtrar datos
    df_filtered = df[
        (df['sector'].isin(selected_sectors)) & 
        (df['attack_type'].isin(selected_attacks)) &
        (df['severity'].isin(selected_severity))
    ]
    
    st.metric("📊 Registros Filtrados", f"{len(df_filtered):,}")
    
    st.markdown("---")
    
    # Análisis temporal
    st.markdown("### 📅 Análisis Temporal")
    
    df_filtered['hour'] = df_filtered['timestamp'].dt.hour
    hourly = df_filtered.groupby(['hour', 'is_attack']).size().reset_index(name='count')
    
    fig_time = px.area(
        hourly,
        x='hour',
        y='count',
        color='is_attack',
        title='Distribución de Eventos por Hora del Día',
        color_discrete_map={0: '#00ff88', 1: '#ff4444'},
        labels={'is_attack': 'Es Ataque', 'hour': 'Hora', 'count': 'Cantidad'}
    )
    fig_time.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
    )
    st.plotly_chart(fig_time, use_container_width=True)
    
    # Top puertos y países
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Top 10 Puertos Atacados")
        port_attacks = df_filtered[df_filtered['is_attack'] == 1]['dst_port'].value_counts().head(10)
        
        fig_ports = px.bar(
            x=port_attacks.index.astype(str),
            y=port_attacks.values,
            title='Puertos Más Atacados',
            color=port_attacks.values,
            color_continuous_scale='Reds',
            labels={'x': 'Puerto', 'y': 'Ataques'}
        )
        fig_ports.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white')
        )
        st.plotly_chart(fig_ports, use_container_width=True)
    
    with col2:
        st.markdown("### 🌍 Origen de Ataques por País")
        country_attacks = df_filtered[df_filtered['is_attack'] == 1]['src_country'].value_counts()
        
        fig_country = px.pie(
            values=country_attacks.values,
            names=country_attacks.index,
            title='Distribución Geográfica de Ataques',
            color_discrete_sequence=px.colors.sequential.Plasma
        )
        fig_country.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white')
        )
        st.plotly_chart(fig_country, use_container_width=True)
    
    # Correlación de features
    st.markdown("### 🔗 Correlación de Variables")
    
    numeric_cols = ['bytes_sent', 'bytes_received', 'packets', 'duration', 'failed_logins', 'unique_destinations']
    corr_matrix = df_filtered[numeric_cols].corr()
    
    fig_corr = px.imshow(
        corr_matrix,
        title='Matriz de Correlación',
        color_continuous_scale='RdBu_r',
        aspect='auto'
    )
    fig_corr.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    st.plotly_chart(fig_corr, use_container_width=True)
    
    # Tabla de datos
    st.markdown("### 📋 Datos Detallados")
    
    st.dataframe(
        df_filtered.sort_values('timestamp', ascending=False).head(100),
        use_container_width=True
    )
    
    # Descarga
    csv = df_filtered.to_csv(index=False)
    st.download_button(
        "📥 Descargar Datos CSV",
        csv,
        f"soc_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        "text/csv",
        use_container_width=True
    )

# ============================================
# MÓDULO: CENTRO DE RESPUESTA
# ============================================
elif menu == "📋 Centro de Respuesta":
    st.markdown("### 📋 Centro de Respuesta a Incidentes")
    
    st.markdown("""
    <div class="metric-card">
        <h4>🎯 Guías de Respuesta por Tipo de Incidente</h4>
        <p>Selecciona un tipo de incidente para ver el protocolo de respuesta recomendado.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Guías de respuesta
    response_guides = {
        "DDoS": {
            "description": "Ataque de Denegación de Servicio Distribuido",
            "immediate": [
                "Identificar origen del tráfico malicioso",
                "Activar reglas de rate limiting en firewall",
                "Contactar ISP para blackholing de IPs",
                "Activar CDN/Scrubbing service"
            ],
            "containment": [
                "Filtrar tráfico por geolocalización si es viable",
                "Bloquear IPs/rangos identificados como maliciosos",
                "Escalar capacidad de infraestructura temporalmente",
                "Activar balanceadores de carga adicionales"
            ],
            "recovery": [
                "Verificar estabilidad de todos los servicios",
                "Documentar IOCs y TTPs del ataque",
                "Actualizar reglas de firewall permanentemente",
                "Generar reporte post-incidente"
            ],
            "commands": [
                "iptables -A INPUT -s <IP_RANGE> -j DROP",
                "nginx --rate-limit 100r/s --burst 50",
                "cloudflare --under-attack-mode enable"
            ]
        },
        "Ransomware": {
            "description": "Malware que cifra archivos y exige rescate",
            "immediate": [
                "DESCONECTAR sistemas infectados de la red",
                "NO apagar equipos (preservar RAM para forense)",
                "Identificar paciente cero y vector de entrada",
                "Activar equipo de respuesta a incidentes"
            ],
            "containment": [
                "Aislar segmentos de red afectados",
                "Bloquear IOCs conocidos en perímetro",
                "Deshabilitar cuentas potencialmente comprometidas",
                "Preservar toda evidencia forense"
            ],
            "recovery": [
                "Restaurar desde backups verificados (NO PAGAR)",
                "Escanear todos los sistemas antes de reconectar",
                "Cambiar TODAS las credenciales del dominio",
                "Notificar a autoridades según corresponda"
            ],
            "commands": [
                "network --isolate --segment infected",
                "edr --quarantine --all-affected",
                "backup --restore --verify-integrity"
            ]
        },
        "Phishing": {
            "description": "Intento de robo de credenciales vía correo",
            "immediate": [
                "Identificar usuarios que interactuaron con el email",
                "Bloquear URLs y dominios maliciosos",
                "Reportar email al proveedor de correo",
                "Notificar a usuarios afectados"
            ],
            "containment": [
                "Restablecer credenciales de usuarios comprometidos",
                "Revisar accesos recientes de cuentas afectadas",
                "Analizar adjuntos en sandbox aislado",
                "Buscar IOCs en logs de otros sistemas"
            ],
            "recovery": [
                "Implementar MFA donde no exista",
                "Reforzar filtros de correo electrónico",
                "Capacitar usuarios afectados",
                "Actualizar simulaciones de phishing"
            ],
            "commands": [
                "email-filter --block-domain malicious.com",
                "ad --force-reset --users affected.txt",
                "mfa --enable --users all"
            ]
        },
        "Data Breach": {
            "description": "Acceso no autorizado y extracción de datos",
            "immediate": [
                "Identificar datos potencialmente expuestos",
                "Determinar vector de ataque y timeline",
                "Preservar logs y evidencia forense",
                "Activar equipo legal y de comunicaciones"
            ],
            "containment": [
                "Revocar accesos de cuentas comprometidas",
                "Implementar controles adicionales de acceso",
                "Monitorear dark web por datos filtrados",
                "Evaluar extensión total del breach"
            ],
            "recovery": [
                "Notificar a reguladores (72h GDPR/HIPAA)",
                "Preparar notificación a personas afectadas",
                "Implementar monitoreo de crédito si aplica",
                "Revisar y fortalecer controles de seguridad"
            ],
            "commands": [
                "forensics --preserve --all-logs",
                "notify --regulator --within 72h",
                "darkweb --monitor --keywords data"
            ]
        },
        "Malware": {
            "description": "Software malicioso detectado en sistemas",
            "immediate": [
                "Aislar sistema infectado de la red",
                "Identificar tipo y familia de malware",
                "Capturar sample para análisis",
                "Buscar IOCs en otros sistemas"
            ],
            "containment": [
                "Bloquear C2 servers en firewall",
                "Actualizar firmas de antivirus/EDR",
                "Escanear sistemas con características similares",
                "Revisar mecanismos de persistencia"
            ],
            "recovery": [
                "Reimaginar sistema infectado completamente",
                "Verificar integridad de datos respaldados",
                "Actualizar software vulnerable",
                "Documentar lecciones aprendidas"
            ],
            "commands": [
                "edr --isolate --host infected-pc",
                "firewall --block c2-server.com",
                "av --scan --full --network"
            ]
        },
        "Insider Threat": {
            "description": "Amenaza originada por personal interno",
            "immediate": [
                "NO alertar al sospechoso directamente",
                "Preservar evidencia de forma silenciosa",
                "Involucrar a RRHH y Legal inmediatamente",
                "Monitorear actividad en tiempo real"
            ],
            "containment": [
                "Preparar revocación coordinada de accesos",
                "Documentar todas las acciones del sospechoso",
                "Identificar todos los datos accedidos",
                "Evaluar daño potencial y real"
            ],
            "recovery": [
                "Revocar accesos de forma coordinada",
                "Recuperar equipos de la empresa",
                "Revisar toda actividad histórica",
                "Evaluar acciones legales pertinentes"
            ],
            "commands": [
                "monitor --user suspect --silent",
                "forensics --preserve --user suspect",
                "ad --disable --user suspect --coordinated"
            ]
        }
    }
    
    # Selector de tipo de incidente
    incident_type = st.selectbox(
        "Seleccionar Tipo de Incidente",
        list(response_guides.keys())
    )
    
    guide = response_guides[incident_type]
    
    st.markdown(f"""
    <div class="attack-card">
        <h4>{incident_type}</h4>
        <p style="color: #ddd;">{guide['description']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Mostrar fases de respuesta
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: rgba(255,0,0,0.15); padding: 20px; border-radius: 15px; border: 2px solid #ff4444;">
            <h4 style="color: #ff4444;">🚨 Respuesta Inmediata</h4>
        </div>
        """, unsafe_allow_html=True)
        for step in guide['immediate']:
            st.markdown(f"- {step}")
    
    with col2:
        st.markdown("""
        <div style="background: rgba(255,170,0,0.15); padding: 20px; border-radius: 15px; border: 2px solid #ffaa00;">
            <h4 style="color: #ffaa00;">🔒 Contención</h4>
        </div>
        """, unsafe_allow_html=True)
        for step in guide['containment']:
            st.markdown(f"- {step}")
    
    with col3:
        st.markdown("""
        <div style="background: rgba(0,255,136,0.15); padding: 20px; border-radius: 15px; border: 2px solid #00ff88;">
            <h4 style="color: #00ff88;">✅ Recuperación</h4>
        </div>
        """, unsafe_allow_html=True)
        for step in guide['recovery']:
            st.markdown(f"- {step}")
    
    # Comandos sugeridos
    st.markdown("### ⌨️ Comandos Sugeridos")
    for cmd in guide['commands']:
        st.code(cmd, language='bash')
    
    st.markdown("---")
    
    # Formulario de nuevo incidente
    st.markdown("### 📝 Registrar Nuevo Incidente")
    
    with st.form("incident_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            inc_type = st.selectbox("Tipo de Incidente", list(response_guides.keys()), key="form_type")
            inc_severity = st.selectbox("Severidad", ["Low", "Medium", "High", "Critical"], key="form_sev")
            inc_source = st.text_input("IP/Sistema Origen", placeholder="192.168.1.100")
        
        with col2:
            inc_target = st.text_input("Sistema Afectado", placeholder="web-server-01")
            inc_assignee = st.text_input("Asignado a", placeholder="Analista SOC")
        
        inc_description = st.text_area(
            "Descripción del Incidente",
            placeholder="Describe los detalles del incidente, IOCs identificados, timeline conocido..."
        )
        
        submitted = st.form_submit_button("📤 Registrar Incidente", use_container_width=True)
        
        if submitted:
            incident_id = f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            st.success(f"✅ Incidente registrado exitosamente!")
            
            st.json({
                "incident_id": incident_id,
                "type": inc_type,
                "severity": inc_severity,
                "source": inc_source,
                "target": inc_target,
                "assignee": inc_assignee,
                "description": inc_description,
                "status": "Open",
                "created": datetime.now().isoformat(),
                "sla": "4 hours" if inc_severity in ["Critical", "High"] else "24 hours"
            })