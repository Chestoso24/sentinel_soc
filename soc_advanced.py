# soc_advanced.py - SOC con ML, Datos Reales y Simulaciones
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
from sklearn.metrics import classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Configuración de página
st.set_page_config(
    page_title="🛡️ SOC Avanzado con ML",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #0a0a0a 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #0a0a0a 100%);
    }
    .metric-card {
        background: linear-gradient(145deg, #1e1e2e, #2a2a4a);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid #00ff88;
        box-shadow: 0 0 20px rgba(0,255,136,0.3);
        margin: 10px 0;
    }
    .attack-card {
        background: linear-gradient(145deg, #2e1e1e, #4a2a2a);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid #ff4444;
        box-shadow: 0 0 20px rgba(255,68,68,0.3);
        margin: 10px 0;
    }
    .hologram-text {
        color: #00ff88;
        text-shadow: 0 0 10px #00ff88, 0 0 20px #00ff88;
        font-family: 'Courier New', monospace;
    }
    .alert-critical {
        background: linear-gradient(90deg, #ff0000, #ff4444);
        color: white;
        padding: 15px;
        border-radius: 10px;
        animation: pulse 1s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    .response-step {
        background: rgba(0,255,136,0.1);
        border-left: 4px solid #00ff88;
        padding: 10px 15px;
        margin: 5px 0;
        border-radius: 0 10px 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# SECCIÓN 1: GENERADOR DE DATOS REALISTAS
# ============================================

class CyberDataGenerator:
    """Genera datos de ciberseguridad realistas para entrenamiento"""
    
    def __init__(self):
        self.attack_types = {
            'DDoS': {'ports': [80, 443, 53], 'protocols': ['TCP', 'UDP'], 'severity': 'high'},
            'Ransomware': {'ports': [445, 139, 3389], 'protocols': ['TCP', 'SMB'], 'severity': 'critical'},
            'SQL_Injection': {'ports': [80, 443, 3306, 5432], 'protocols': ['TCP', 'HTTP'], 'severity': 'high'},
            'Brute_Force': {'ports': [22, 3389, 21], 'protocols': ['TCP', 'SSH'], 'severity': 'medium'},
            'Phishing': {'ports': [25, 587, 993], 'protocols': ['TCP', 'SMTP'], 'severity': 'medium'},
            'Malware': {'ports': [443, 8080, 4444], 'protocols': ['TCP', 'HTTP'], 'severity': 'critical'},
            'Port_Scan': {'ports': list(range(1, 1024)), 'protocols': ['TCP', 'UDP'], 'severity': 'low'},
            'Data_Exfiltration': {'ports': [443, 53, 8443], 'protocols': ['TCP', 'DNS'], 'severity': 'critical'},
            'Man_in_the_Middle': {'ports': [80, 443], 'protocols': ['TCP', 'ARP'], 'severity': 'high'},
            'Zero_Day': {'ports': [0], 'protocols': ['Unknown'], 'severity': 'critical'}
        }
        
        self.sectors = ['Healthcare', 'Energy', 'Finance', 'Government', 'Transport', 'Telecom']
        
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
                    'src_ip': f"192.168.{np.random.randint(1,255)}.{np.random.randint(1,255)}",
                    'dst_ip': f"10.0.{np.random.randint(1,10)}.{np.random.randint(1,255)}",
                    'src_port': np.random.randint(49152, 65535),
                    'dst_port': np.random.choice(attack_info['ports']) if attack_info['ports'][0] != 0 else np.random.randint(1, 65535),
                    'protocol': np.random.choice(attack_info['protocols']),
                    'bytes_sent': np.random.randint(1000, 1000000) if attack_type == 'DDoS' else np.random.randint(100, 50000),
                    'bytes_received': np.random.randint(100, 10000),
                    'packets': np.random.randint(100, 10000) if attack_type == 'DDoS' else np.random.randint(1, 500),
                    'duration': np.random.exponential(10) if attack_type != 'DDoS' else np.random.exponential(100),
                    'flags': np.random.choice(['SYN', 'ACK', 'FIN', 'RST', 'PSH']),
                    'sector': np.random.choice(self.sectors),
                    'attack_type': attack_type,
                    'is_attack': 1,
                    'severity': attack_info['severity']
                }
            else:
                record = {
                    'timestamp': datetime.now() - timedelta(minutes=np.random.randint(0, 10080)),
                    'src_ip': f"192.168.{np.random.randint(1,255)}.{np.random.randint(1,255)}",
                    'dst_ip': f"10.0.{np.random.randint(1,10)}.{np.random.randint(1,255)}",
                    'src_port': np.random.randint(49152, 65535),
                    'dst_port': np.random.choice([80, 443, 22, 25, 53, 3306]),
                    'protocol': np.random.choice(['TCP', 'UDP', 'HTTP', 'HTTPS']),
                    'bytes_sent': np.random.randint(100, 10000),
                    'bytes_received': np.random.randint(100, 50000),
                    'packets': np.random.randint(1, 100),
                    'duration': np.random.exponential(5),
                    'flags': np.random.choice(['SYN', 'ACK', 'FIN']),
                    'sector': np.random.choice(self.sectors),
                    'attack_type': 'Normal',
                    'is_attack': 0,
                    'severity': 'none'
                }
            
            data.append(record)
        
        return pd.DataFrame(data)

# ============================================
# SECCIÓN 2: MODELOS DE MACHINE LEARNING
# ============================================

class MLSecurityModels:
    """Modelos de ML para detección de amenazas"""
    
    def __init__(self):
        self.isolation_forest = None
        self.random_forest = None
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        
    def prepare_features(self, df):
        """Prepara features para ML"""
        features = df[['bytes_sent', 'bytes_received', 'packets', 'duration', 'dst_port']].copy()
        features['bytes_ratio'] = features['bytes_sent'] / (features['bytes_received'] + 1)
        features['packets_per_second'] = features['packets'] / (features['duration'] + 0.1)
        features['avg_packet_size'] = features['bytes_sent'] / (features['packets'] + 1)
        return features
    
    def train_anomaly_detector(self, df):
        """Entrena Isolation Forest para detección de anomalías"""
        features = self.prepare_features(df)
        X_scaled = self.scaler.fit_transform(features)
        
        self.isolation_forest = IsolationForest(
            contamination=0.15,
            random_state=42,
            n_estimators=100
        )
        self.isolation_forest.fit(X_scaled)
        
        predictions = self.isolation_forest.predict(X_scaled)
        df['anomaly_score'] = self.isolation_forest.decision_function(X_scaled)
        df['is_anomaly'] = (predictions == -1).astype(int)
        
        return df
    
    def train_attack_classifier(self, df):
        """Entrena Random Forest para clasificación de ataques"""
        features = self.prepare_features(df)
        X_scaled = self.scaler.fit_transform(features)
        
        y = self.label_encoder.fit_transform(df['attack_type'])
        
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42
        )
        
        self.random_forest = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=10
        )
        self.random_forest.fit(X_train, y_train)
        
        accuracy = self.random_forest.score(X_test, y_test)
        
        return accuracy, self.label_encoder.classes_
    
    def predict_threat(self, record):
        """Predice si un registro es una amenaza"""
        if self.isolation_forest is None:
            return None, None
        
        features = pd.DataFrame([{
            'bytes_sent': record['bytes_sent'],
            'bytes_received': record['bytes_received'],
            'packets': record['packets'],
            'duration': record['duration'],
            'dst_port': record['dst_port']
        }])
        features['bytes_ratio'] = features['bytes_sent'] / (features['bytes_received'] + 1)
        features['packets_per_second'] = features['packets'] / (features['duration'] + 0.1)
        features['avg_packet_size'] = features['bytes_sent'] / (features['packets'] + 1)
        
        X_scaled = self.scaler.transform(features)
        
        anomaly = self.isolation_forest.predict(X_scaled)[0]
        anomaly_score = self.isolation_forest.decision_function(X_scaled)[0]
        
        if self.random_forest is not None:
            attack_type_idx = self.random_forest.predict(X_scaled)[0]
            attack_type = self.label_encoder.inverse_transform([attack_type_idx])[0]
            confidence = max(self.random_forest.predict_proba(X_scaled)[0])
        else:
            attack_type = "Unknown"
            confidence = 0
        
        return {
            'is_anomaly': anomaly == -1,
            'anomaly_score': anomaly_score,
            'attack_type': attack_type,
            'confidence': confidence
        }

# ============================================
# SECCIÓN 3: SIMULADOR DE ATAQUES
# ============================================

class AttackSimulator:
    """Simulador de escenarios de ciberataques"""
    
    def __init__(self):
        self.scenarios = {
            'DDoS_Healthcare': {
                'name': '🏥 DDoS contra Hospital',
                'description': 'Ataque de denegación de servicio contra sistemas hospitalarios críticos',
                'target': 'Sistema de Historia Clínica Electrónica',
                'impact': 'Interrupción de servicios médicos, retrasos en emergencias',
                'timeline': [
                    {'time': '00:00', 'event': 'Inicio de reconocimiento de red', 'severity': 'low'},
                    {'time': '00:15', 'event': 'Escaneo de puertos detectado', 'severity': 'medium'},
                    {'time': '00:30', 'event': 'Tráfico anómalo incrementa 500%', 'severity': 'high'},
                    {'time': '00:45', 'event': 'Servidores web saturados', 'severity': 'critical'},
                    {'time': '01:00', 'event': 'Sistema HCE inaccesible', 'severity': 'critical'},
                ],
                'response_steps': [
                    '1️⃣ Activar protocolo de incidentes críticos',
                    '2️⃣ Notificar al equipo de TI y dirección médica',
                    '3️⃣ Activar mitigación DDoS (rate limiting, blackholing)',
                    '4️⃣ Redirigir tráfico a través de CDN/scrubbing center',
                    '5️⃣ Activar sistemas de respaldo para emergencias',
                    '6️⃣ Documentar y preservar evidencia forense',
                    '7️⃣ Notificar a autoridades si es necesario'
                ]
            },
            'Ransomware_Energy': {
                'name': '⚡ Ransomware en Red Eléctrica',
                'description': 'Ataque de ransomware contra infraestructura energética',
                'target': 'SCADA de Central Eléctrica',
                'impact': 'Posible interrupción del suministro eléctrico',
                'timeline': [
                    {'time': '00:00', 'event': 'Email de phishing recibido', 'severity': 'low'},
                    {'time': '02:00', 'event': 'Macro maliciosa ejecutada', 'severity': 'medium'},
                    {'time': '04:00', 'event': 'Movimiento lateral detectado', 'severity': 'high'},
                    {'time': '06:00', 'event': 'Acceso a red OT comprometido', 'severity': 'critical'},
                    {'time': '08:00', 'event': 'Cifrado de sistemas iniciado', 'severity': 'critical'},
                ],
                'response_steps': [
                    '1️⃣ AISLAR inmediatamente sistemas afectados',
                    '2️⃣ Desconectar red OT de red IT',
                    '3️⃣ Activar Centro de Control de respaldo',
                    '4️⃣ Notificar a CERT nacional y reguladores',
                    '5️⃣ Evaluar extensión del cifrado',
                    '6️⃣ NO PAGAR rescate - contactar autoridades',
                    '7️⃣ Iniciar restauración desde backups verificados'
                ]
            },
            'DataBreach_Government': {
                'name': '🏛️ Filtración de Datos Gubernamentales',
                'description': 'Exfiltración de datos sensibles de ciudadanos',
                'target': 'Base de datos de identificación nacional',
                'impact': 'Exposición de datos personales de millones de ciudadanos',
                'timeline': [
                    {'time': 'Día 1', 'event': 'Compromiso de credenciales vía phishing', 'severity': 'medium'},
                    {'time': 'Día 3', 'event': 'Escalación de privilegios', 'severity': 'high'},
                    {'time': 'Día 7', 'event': 'Acceso a base de datos principal', 'severity': 'critical'},
                    {'time': 'Día 14', 'event': 'Transferencia de datos a servidor externo', 'severity': 'critical'},
                    {'time': 'Día 21', 'event': 'Datos aparecen en dark web', 'severity': 'critical'},
                ],
                'response_steps': [
                    '1️⃣ Identificar y revocar credenciales comprometidas',
                    '2️⃣ Bloquear IPs de exfiltración',
                    '3️⃣ Preservar logs y evidencia forense',
                    '4️⃣ Evaluar alcance de datos expuestos',
                    '5️⃣ Notificar a autoridad de protección de datos',
                    '6️⃣ Preparar notificación a ciudadanos afectados',
                    '7️⃣ Implementar monitoreo de dark web'
                ]
            },
            'SCADA_Transport': {
                'name': '🚇 Manipulación de Sensores de Metro',
                'description': 'Ataque a sistema de control de tráfico ferroviario',
                'target': 'Sistema de señalización y control de trenes',
                'impact': 'Riesgo de colisiones o descarrilamientos',
                'timeline': [
                    {'time': '00:00', 'event': 'Acceso no autorizado a red de mantenimiento', 'severity': 'medium'},
                    {'time': '00:30', 'event': 'Exploración de protocolos SCADA', 'severity': 'high'},
                    {'time': '01:00', 'event': 'Inyección de comandos falsos', 'severity': 'critical'},
                    {'time': '01:15', 'event': 'Sensores reportan datos incorrectos', 'severity': 'critical'},
                    {'time': '01:30', 'event': 'Sistema de señales comprometido', 'severity': 'critical'},
                ],
                'response_steps': [
                    '1️⃣ PARAR todos los trenes inmediatamente',
                    '2️⃣ Cambiar a control manual',
                    '3️⃣ Aislar sistemas SCADA de la red',
                    '4️⃣ Verificar integridad física de vías',
                    '5️⃣ Activar protocolo de emergencia de transporte',
                    '6️⃣ Notificar a pasajeros y autoridades',
                    '7️⃣ Restaurar sistemas desde imagen limpia'
                ]
            }
        }
    
    def get_scenario(self, scenario_key):
        return self.scenarios.get(scenario_key)
    
    def simulate_attack_flow(self, scenario_key):
        """Genera flujo de ataque para visualización"""
        scenario = self.scenarios[scenario_key]
        return scenario['timeline']

# ============================================
# SECCIÓN 4: VISUALIZACIÓN 3D DE RED
# ============================================

def create_3d_network(df, attack_paths=None):
    """Crea visualización 3D de la red con ataques"""
    
    # Generar nodos de red
    nodes = {
        'Firewall': {'pos': [0, 0, 5], 'type': 'security', 'color': '#00ff88'},
        'Router_Core': {'pos': [0, 0, 3], 'type': 'network', 'color': '#4488ff'},
        'Switch_DMZ': {'pos': [-3, 0, 2], 'type': 'network', 'color': '#4488ff'},
        'Switch_Internal': {'pos': [3, 0, 2], 'type': 'network', 'color': '#4488ff'},
        'Web_Server': {'pos': [-4, -2, 1], 'type': 'server', 'color': '#ffaa00'},
        'DB_Server': {'pos': [-2, -2, 1], 'type': 'server', 'color': '#ffaa00'},
        'Mail_Server': {'pos': [-4, 2, 1], 'type': 'server', 'color': '#ffaa00'},
        'App_Server': {'pos': [2, -2, 1], 'type': 'server', 'color': '#ffaa00'},
        'SCADA': {'pos': [4, -2, 1], 'type': 'ot', 'color': '#ff4444'},
        'Workstation_1': {'pos': [2, 2, 0], 'type': 'endpoint', 'color': '#888888'},
        'Workstation_2': {'pos': [4, 2, 0], 'type': 'endpoint', 'color': '#888888'},
        'IoT_Sensors': {'pos': [4, 0, 0], 'type': 'iot', 'color': '#aa44ff'},
        'Attacker': {'pos': [0, 0, 8], 'type': 'threat', 'color': '#ff0000'},
    }
    
    # Conexiones normales
    edges = [
        ('Firewall', 'Router_Core'),
        ('Router_Core', 'Switch_DMZ'),
        ('Router_Core', 'Switch_Internal'),
        ('Switch_DMZ', 'Web_Server'),
        ('Switch_DMZ', 'DB_Server'),
        ('Switch_DMZ', 'Mail_Server'),
        ('Switch_Internal', 'App_Server'),
        ('Switch_Internal', 'SCADA'),
        ('Switch_Internal', 'Workstation_1'),
        ('Switch_Internal', 'Workstation_2'),
        ('SCADA', 'IoT_Sensors'),
    ]
    
    # Crear traces para nodos
    node_traces = []
    for name, info in nodes.items():
        size = 20 if info['type'] in ['security', 'threat'] else 15
        symbol = 'diamond' if info['type'] == 'threat' else 'circle'
        
        node_traces.append(go.Scatter3d(
            x=[info['pos'][0]],
            y=[info['pos'][1]],
            z=[info['pos'][2]],
            mode='markers+text',
            marker=dict(size=size, color=info['color'], symbol=symbol,
                       line=dict(width=2, color='white')),
            text=[name],
            textposition='top center',
            textfont=dict(size=10, color='white'),
            name=name,
            hoverinfo='text',
            hovertext=f"{name}<br>Type: {info['type']}"
        ))
    
    # Crear traces para conexiones
    edge_x, edge_y, edge_z = [], [], []
    for edge in edges:
        x0, y0, z0 = nodes[edge[0]]['pos']
        x1, y1, z1 = nodes[edge[1]]['pos']
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
        edge_z.extend([z0, z1, None])
    
    edge_trace = go.Scatter3d(
        x=edge_x, y=edge_y, z=edge_z,
        mode='lines',
        line=dict(color='#00ff88', width=3),
        hoverinfo='none',
        name='Connections'
    )
    
    # Ruta de ataque (si existe)
    attack_traces = []
    if attack_paths:
        for path in attack_paths:
            ax, ay, az = [], [], []
            for node in path:
                if node in nodes:
                    ax.append(nodes[node]['pos'][0])
                    ay.append(nodes[node]['pos'][1])
                    az.append(nodes[node]['pos'][2])
            
            attack_traces.append(go.Scatter3d(
                x=ax, y=ay, z=az,
                mode='lines',
                line=dict(color='#ff0000', width=6, dash='dash'),
                name='🚨 Attack Path'
            ))
    
    # Crear figura
    fig = go.Figure(data=[edge_trace] + node_traces + attack_traces)
    
    fig.update_layout(
        scene=dict(
            xaxis=dict(showgrid=False, showticklabels=False, title=''),
            yaxis=dict(showgrid=False, showticklabels=False, title=''),
            zaxis=dict(showgrid=False, showticklabels=False, title=''),
            bgcolor='rgba(0,0,0,0)',
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.2))
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=True,
        legend=dict(
            bgcolor='rgba(0,0,0,0.5)',
            font=dict(color='white')
        ),
        height=600
    )
    
    return fig

# ============================================
# SECCIÓN 5: INTERFAZ PRINCIPAL
# ============================================

def main():
    # Inicializar estado
    if 'data' not in st.session_state:
        generator = CyberDataGenerator()
        st.session_state.data = generator.generate_network_traffic(10000)
        st.session_state.ml_models = MLSecurityModels()
        st.session_state.attack_simulator = AttackSimulator()
        st.session_state.models_trained = False
        st.session_state.active_simulation = None
    
    # Header
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1 class='hologram-text'>🛡️ CENTRO DE OPERACIONES DE SEGURIDAD</h1>
        <h3 style='color: #00ff88;'>Sistema Avanzado con Machine Learning</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.markdown("## 🎛️ Panel de Control")
    
    menu = st.sidebar.selectbox(
        "Seleccionar Módulo",
        ["📊 Dashboard Principal", "🤖 Machine Learning", "🎮 Simulador de Ataques", 
         "🌐 Visualización 3D de Red", "📈 Análisis de Datos", "📋 Centro de Respuesta"]
    )
    
    # ================================
    # DASHBOARD PRINCIPAL
    # ================================
    if menu == "📊 Dashboard Principal":
        st.markdown("### 📊 Dashboard en Tiempo Real")
        
        df = st.session_state.data
        
        # Métricas principales
        col1, col2, col3, col4 = st.columns(4)
        
        total_events = len(df)
        total_attacks = df['is_attack'].sum()
        attack_rate = (total_attacks / total_events) * 100
        critical_attacks = len(df[df['severity'] == 'critical'])
        
        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <h4 style='color: #00ff88;'>📊 Total Eventos</h4>
                <h2 style='color: white;'>{total_events:,}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='attack-card'>
                <h4 style='color: #ff4444;'>🚨 Ataques Detectados</h4>
                <h2 style='color: white;'>{total_attacks:,}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class='metric-card'>
                <h4 style='color: #ffaa00;'>📈 Tasa de Ataque</h4>
                <h2 style='color: white;'>{attack_rate:.1f}%</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class='attack-card'>
                <h4 style='color: #ff0000;'>⚠️ Críticos</h4>
                <h2 style='color: white;'>{critical_attacks}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        # Gráficos
        col1, col2 = st.columns(2)
        
        with col1:
            # Distribución de ataques
            attack_counts = df[df['is_attack'] == 1]['attack_type'].value_counts()
            fig_attacks = px.pie(
                values=attack_counts.values,
                names=attack_counts.index,
                title='Distribución de Tipos de Ataque',
                color_discrete_sequence=px.colors.sequential.Reds_r
            )
            fig_attacks.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white')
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
                font=dict(color='white')
            )
            st.plotly_chart(fig_sector, use_container_width=True)
        
        # Timeline de eventos
        st.markdown("### 📅 Timeline de Eventos Recientes")
        df_sorted = df.sort_values('timestamp', ascending=False).head(20)
        
        for _, row in df_sorted.iterrows():
            if row['is_attack'] == 1:
                severity_color = {'low': '🟡', 'medium': '🟠', 'high': '🔴', 'critical': '⚫'}
                st.markdown(f"""
                <div class='attack-card'>
                    <strong>{severity_color.get(row['severity'], '⚪')} {row['attack_type']}</strong> | 
                    {row['src_ip']} → {row['dst_ip']}:{row['dst_port']} | 
                    Sector: {row['sector']} | 
                    {row['timestamp'].strftime('%Y-%m-%d %H:%M')}
                </div>
                """, unsafe_allow_html=True)
    
    # ================================
    # MACHINE LEARNING
    # ================================
    elif menu == "🤖 Machine Learning":
        st.markdown("### 🤖 Centro de Machine Learning")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class='metric-card'>
                <h4 style='color: #00ff88;'>🔍 Isolation Forest</h4>
                <p style='color: #aaa;'>Detección de anomalías no supervisada</p>
                <ul style='color: white;'>
                    <li>Detecta comportamientos inusuales</li>
                    <li>No requiere datos etiquetados</li>
                    <li>Ideal para amenazas desconocidas</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class='metric-card'>
                <h4 style='color: #4488ff;'>🎯 Random Forest</h4>
                <p style='color: #aaa;'>Clasificación supervisada de ataques</p>
                <ul style='color: white;'>
                    <li>Clasifica tipos de ataque conocidos</li>
                    <li>Alta precisión con datos etiquetados</li>
                    <li>Proporciona confianza de predicción</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        if st.button("🚀 Entrenar Modelos de ML", type="primary"):
            with st.spinner("Entrenando modelos..."):
                progress = st.progress(0)
                
                # Entrenar Isolation Forest
                st.info("📊 Preparando datos...")
                progress.progress(20)
                time.sleep(0.5)
                
                st.info("🔍 Entrenando Isolation Forest...")
                st.session_state.data = st.session_state.ml_models.train_anomaly_detector(
                    st.session_state.data
                )
                progress.progress(50)
                time.sleep(0.5)
                
                st.info("🎯 Entrenando Random Forest Classifier...")
                accuracy, classes = st.session_state.ml_models.train_attack_classifier(
                    st.session_state.data
                )
                progress.progress(100)
                
                st.session_state.models_trained = True
                st.session_state.model_accuracy = accuracy
                st.session_state.model_classes = classes
                
                st.success(f"✅ Modelos entrenados exitosamente!")
                st.balloons()
        
        if st.session_state.models_trained:
            st.markdown("### 📊 Resultados del Entrenamiento")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Precisión del Clasificador", f"{st.session_state.model_accuracy:.2%}")
            
            with col2:
                anomalies = st.session_state.data['is_anomaly'].sum() if 'is_anomaly' in st.session_state.data.columns else 0
                st.metric("Anomalías Detectadas", anomalies)
            
            with col3:
                st.metric("Clases de Ataque", len(st.session_state.model_classes))
            
            # Visualización de anomalías
            if 'anomaly_score' in st.session_state.data.columns:
                st.markdown("### 🔍 Distribución de Scores de Anomalía")
                
                fig = px.histogram(
                    st.session_state.data,
                    x='anomaly_score',
                    color='is_attack',
                    nbins=50,
                    title='Distribución de Anomaly Score (Isolation Forest)',
                    color_discrete_map={0: '#00ff88', 1: '#ff4444'}
                )
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white')
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Predicción en tiempo real
            st.markdown("### 🎯 Predicción en Tiempo Real")
            st.markdown("Ingresa datos de un evento de red para clasificarlo:")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                bytes_sent = st.number_input("Bytes Enviados", min_value=0, value=5000)
                packets = st.number_input("Paquetes", min_value=1, value=100)
            with col2:
                bytes_received = st.number_input("Bytes Recibidos", min_value=0, value=1000)
                duration = st.number_input("Duración (seg)", min_value=0.1, value=5.0)
            with col3:
                dst_port = st.number_input("Puerto Destino", min_value=1, max_value=65535, value=443)
            
            if st.button("🔮 Analizar Evento"):
                record = {
                    'bytes_sent': bytes_sent,
                    'bytes_received': bytes_received,
                    'packets': packets,
                    'duration': duration,
                    'dst_port': dst_port
                }
                
                result = st.session_state.ml_models.predict_threat(record)
                
                if result:
                    if result['is_anomaly']:
                        st.error(f"""
                        ⚠️ **ANOMALÍA DETECTADA**
                        - Tipo de Ataque Probable: {result['attack_type']}
                        - Confianza: {result['confidence']:.2%}
                        - Score de Anomalía: {result['anomaly_score']:.4f}
                        """)
                    else:
                        st.success(f"""
                        ✅ **Tráfico Normal**
                        - Clasificación: {result['attack_type']}
                        - Score de Anomalía: {result['anomaly_score']:.4f}
                        """)
    
    # ================================
    # SIMULADOR DE ATAQUES
    # ================================
    elif menu == "🎮 Simulador de Ataques":
        st.markdown("### 🎮 Simulador de Escenarios de Ciberataque")
        
        st.markdown("""
        <div class='metric-card'>
            <p style='color: #aaa;'>
            Selecciona un escenario para simular un ciberataque en un entorno controlado.
            Esto permite entrenar al personal en respuesta a incidentes.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        simulator = st.session_state.attack_simulator
        
        scenario_options = {
            'DDoS_Healthcare': '🏥 DDoS contra Hospital',
            'Ransomware_Energy': '⚡ Ransomware en Red Eléctrica',
            'DataBreach_Government': '🏛️ Filtración de Datos Gubernamentales',
            'SCADA_Transport': '🚇 Manipulación de Sensores de Metro'
        }
        
        selected = st.selectbox("Seleccionar Escenario", list(scenario_options.keys()),
                               format_func=lambda x: scenario_options[x])
        
        if st.button("🚀 Iniciar Simulación", type="primary"):
            st.session_state.active_simulation = selected
        
        if st.session_state.active_simulation:
            scenario = simulator.get_scenario(st.session_state.active_simulation)
            
            st.markdown(f"""
            <div class='alert-critical'>
                <h3>🚨 ALERTA: {scenario['name']}</h3>
                <p><strong>Objetivo:</strong> {scenario['target']}</p>
                <p><strong>Impacto Potencial:</strong> {scenario['impact']}</p>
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
                <div style='background: linear-gradient(90deg, {color}22, transparent);
                            border-left: 4px solid {color};
                            padding: 10px 15px;
                            margin: 5px 0;
                            border-radius: 0 10px 10px 0;'>
                    <strong style='color: {color};'>[{event['time']}]</strong>
                    <span style='color: white;'> {event['event']}</span>
                    <span style='color: {color}; float: right;'>● {event['severity'].upper()}</span>
                </div>
                """, unsafe_allow_html=True)
            
            # Pasos de respuesta
            st.markdown("### 📋 Protocolo de Respuesta")
            
            for step in scenario['response_steps']:
                st.markdown(f"""
                <div class='response-step'>
                    <span style='color: white;'>{step}</span>
                </div>
                """, unsafe_allow_html=True)
            
            # Visualización 3D con ruta de ataque
            st.markdown("### 🌐 Visualización de la Ruta de Ataque")
            
            attack_paths = [['Attacker', 'Firewall', 'Router_Core', 'Switch_DMZ', 'Web_Server']]
            if 'SCADA' in scenario['target']:
                attack_paths = [['Attacker', 'Firewall', 'Router_Core', 'Switch_Internal', 'SCADA', 'IoT_Sensors']]
            
            fig_3d = create_3d_network(st.session_state.data, attack_paths)
            st.plotly_chart(fig_3d, use_container_width=True)
            
            if st.button("🔄 Reiniciar Simulación"):
                st.session_state.active_simulation = None
                st.rerun()
    
    # ================================
    # VISUALIZACIÓN 3D DE RED
    # ================================
    elif menu == "🌐 Visualización 3D de Red":
        st.markdown("### 🌐 Topología de Red 3D Interactiva")
        
        st.markdown("""
        <div class='metric-card'>
            <p style='color: #aaa;'>
            Visualización holográfica de la infraestructura de red. 
            Interactúa con el modelo 3D usando el mouse para rotar y hacer zoom.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Opciones de visualización
        col1, col2 = st.columns(2)
        with col1:
            show_attacks = st.checkbox("🔴 Mostrar ataques activos", value=True)
        with col2:
            highlight_critical = st.checkbox("⚠️ Resaltar sistemas críticos", value=True)
        
        # Generar rutas de ataque basadas en datos
        attack_paths = None
        if show_attacks:
            recent_attacks = st.session_state.data[st.session_state.data['is_attack'] == 1].head(5)
            if len(recent_attacks) > 0:
                attack_paths = [['Attacker', 'Firewall', 'Router_Core', 'Switch_DMZ', 'Web_Server']]
        
        fig_3d = create_3d_network(st.session_state.data, attack_paths)
        st.plotly_chart(fig_3d, use_container_width=True)
        
        # Leyenda
        st.markdown("""
        ### 📖 Leyenda
        | Color | Tipo de Nodo |
        |-------|--------------|
        | 🟢 Verde | Dispositivos de Seguridad |
        | 🔵 Azul | Equipos de Red |
        | 🟠 Naranja | Servidores |
        | 🔴 Rojo | Sistemas OT/SCADA |
        | ⚫ Gris | Endpoints |
        | 🟣 Púrpura | IoT |
        | ❌ Rojo (diamante) | Atacante |
        """)
    
    # ================================
    # ANÁLISIS DE DATOS
    # ================================
    elif menu == "📈 Análisis de Datos":
        st.markdown("### 📈 Análisis Avanzado de Datos")
        
        df = st.session_state.data
        
        # Filtros
        st.sidebar.markdown("### 🔧 Filtros")
        selected_sectors = st.sidebar.multiselect(
            "Sectores",
            df['sector'].unique(),
            default=df['sector'].unique()
        )
        
        selected_attacks = st.sidebar.multiselect(
            "Tipos de Ataque",
            df['attack_type'].unique(),
            default=df['attack_type'].unique()
        )
        
        # Filtrar datos
        df_filtered = df[
            (df['sector'].isin(selected_sectors)) & 
            (df['attack_type'].isin(selected_attacks))
        ]
        
        st.metric("Registros Filtrados", f"{len(df_filtered):,}")
        
        # Análisis temporal
        st.markdown("### 📅 Análisis Temporal")
        df_filtered['hour'] = df_filtered['timestamp'].dt.hour
        hourly = df_filtered.groupby(['hour', 'is_attack']).size().reset_index(name='count')
        
        fig_time = px.line(
            hourly,
            x='hour',
            y='count',
            color='is_attack',
            title='Distribución de Eventos por Hora',
            color_discrete_map={0: '#00ff88', 1: '#ff4444'}
        )
        fig_time.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white')
        )
        st.plotly_chart(fig_time, use_container_width=True)
        
        # Heatmap de puertos
        st.markdown("### 🎯 Puertos Más Atacados")
        port_attacks = df_filtered[df_filtered['is_attack'] == 1]['dst_port'].value_counts().head(10)
        
        fig_ports = px.bar(
            x=port_attacks.index.astype(str),
            y=port_attacks.values,
            title='Top 10 Puertos Atacados',
            color=port_attacks.values,
            color_continuous_scale='Reds'
        )
        fig_ports.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            xaxis_title='Puerto',
            yaxis_title='Número de Ataques'
        )
        st.plotly_chart(fig_ports, use_container_width=True)
        
        # Tabla de datos
        st.markdown("### 📋 Datos Detallados")
        st.dataframe(
            df_filtered.sort_values('timestamp', ascending=False).head(100),
            use_container_width=True
        )
        
        # Descargar datos
        csv = df_filtered.to_csv(index=False)
        st.download_button(
            "📥 Descargar Datos CSV",
            csv,
            "soc_data.csv",
            "text/csv"
        )
    
    # ================================
    # CENTRO DE RESPUESTA
    # ================================
    elif menu == "📋 Centro de Respuesta":
        st.markdown("### 📋 Centro de Respuesta a Incidentes")
        
        st.markdown("""
        <div class='metric-card'>
            <h4 style='color: #00ff88;'>🎯 Guías de Respuesta por Tipo de Incidente</h4>
        </div>
        """, unsafe_allow_html=True)
        
        incident_type = st.selectbox(
            "Seleccionar Tipo de Incidente",
            ["DDoS", "Ransomware", "Phishing", "Data Breach", "Malware", "Insider Threat"]
        )
        
        response_guides = {
            "DDoS": {
                "immediate": [
                    "Identificar origen del tráfico malicioso",
                    "Activar reglas de rate limiting",
                    "Contactar ISP para blackholing",
                    "Activar CDN/Scrubbing service"
                ],
                "containment": [
                    "Filtrar tráfico por geolocalización",
                    "Bloquear IPs/rangos identificados",
                    "Escalar capacidad de infraestructura",
                    "Activar balanceadores de carga"
                ],
                "recovery": [
                    "Verificar estabilidad de servicios",
                    "Documentar IOCs del ataque",
                    "Actualizar reglas de firewall",
                    "Generar reporte post-incidente"
                ]
            },
            "Ransomware": {
                "immediate": [
                    "DESCONECTAR sistemas infectados de la red",
                    "NO apagar equipos (preservar RAM)",
                    "Identificar paciente cero",
                    "Activar equipo de respuesta a incidentes"
                ],
                "containment": [
                    "Aislar segmentos de red afectados",
                    "Bloquear IOCs en perímetro",
                    "Deshabilitar cuentas comprometidas",
                    "Preservar evidencia forense"
                ],
                "recovery": [
                    "Restaurar desde backups verificados",
                    "Escanear sistemas antes de reconectar",
                    "Cambiar todas las credenciales",
                    "Notificar a autoridades si aplica"
                ]
            },
            "Phishing": {
                "immediate": [
                    "Identificar usuarios que hicieron clic",
                    "Bloquear URLs maliciosas",
                    "Reportar email al proveedor",
                    "Notificar a usuarios afectados"
                ],
                "containment": [
                    "Restablecer credenciales comprometidas",
                    "Revisar accesos sospechosos",
                    "Analizar adjuntos en sandbox",
                    "Buscar indicadores de compromiso"
                ],
                "recovery": [
                    "Implementar MFA donde falta",
                    "Reforzar filtros de email",
                    "Capacitar usuarios afectados",
                    "Actualizar simulaciones de phishing"
                ]
            },
            "Data Breach": {
                "immediate": [
                    "Identificar datos expuestos",
                    "Determinar vector de ataque",
                    "Preservar logs y evidencia",
                    "Activar equipo legal"
                ],
                "containment": [
                    "Revocar accesos comprometidos",
                    "Implementar controles adicionales",
                    "Monitorear dark web",
                    "Evaluar extensión del breach"
                ],
                "recovery": [
                    "Notificar a reguladores (72h GDPR)",
                    "Notificar a afectados",
                    "Implementar monitoreo de crédito",
                    "Revisar y mejorar controles"
                ]
            },
            "Malware": {
                "immediate": [
                    "Aislar sistema infectado",
                    "Identificar tipo de malware",
                    "Capturar sample para análisis",
                    "Buscar IOCs en otros sistemas"
                ],
                "containment": [
                    "Bloquear C2 en firewall",
                    "Actualizar firmas de antivirus",
                    "Escanear sistemas similares",
                    "Revisar persistencia"
                ],
                "recovery": [
                    "Reimaginar sistema infectado",
                    "Verificar integridad de datos",
                    "Actualizar software vulnerable",
                    "Documentar lecciones aprendidas"
                ]
            },
            "Insider Threat": {
                "immediate": [
                    "No alertar al sospechoso",
                    "Preservar evidencia silenciosamente",
                    "Involucrar a RRHH y Legal",
                    "Monitorear actividad en tiempo real"
                ],
                "containment": [
                    "Preparar revocación de accesos",
                    "Documentar todas las acciones",
                    "Identificar datos accedidos",
                    "Evaluar daño potencial"
                ],
                "recovery": [
                    "Revocar accesos coordinadamente",
                    "Recuperar equipos de la empresa",
                    "Revisar actividad histórica",
                    "Evaluar acciones legales"
                ]
            }
        }
        
        guide = response_guides.get(incident_type, {})
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div style='background: rgba(255,0,0,0.2); padding: 15px; border-radius: 10px; border: 1px solid #ff4444;'>
                <h4 style='color: #ff4444;'>🚨 Respuesta Inmediata</h4>
            </div>
            """, unsafe_allow_html=True)
            for step in guide.get("immediate", []):
                st.markdown(f"- {step}")
        
        with col2:
            st.markdown("""
            <div style='background: rgba(255,170,0,0.2); padding: 15px; border-radius: 10px; border: 1px solid #ffaa00;'>
                <h4 style='color: #ffaa00;'>🔒 Contención</h4>
            </div>
            """, unsafe_allow_html=True)
            for step in guide.get("containment", []):
                st.markdown(f"- {step}")
        
        with col3:
            st.markdown("""
            <div style='background: rgba(0,255,136,0.2); padding: 15px; border-radius: 10px; border: 1px solid #00ff88;'>
                <h4 style='color: #00ff88;'>✅ Recuperación</h4>
            </div>
            """, unsafe_allow_html=True)
            for step in guide.get("recovery", []):
                st.markdown(f"- {step}")
        
        # Formulario de nuevo incidente
        st.markdown("---")
        st.markdown("### 📝 Registrar Nuevo Incidente")
        
        with st.form("incident_form"):
            col1, col2 = st.columns(2)
            with col1:
                inc_type = st.selectbox("Tipo", list(response_guides.keys()))
                inc_severity = st.selectbox("Severidad", ["Low", "Medium", "High", "Critical"])
            with col2:
                inc_source = st.text_input("Fuente/IP")
                inc_target = st.text_input("Sistema Afectado")
            
            inc_description = st.text_area("Descripción del Incidente")
            
            submitted = st.form_submit_button("📤 Registrar Incidente")
            if submitted:
                st.success("✅ Incidente registrado exitosamente!")
                st.json({
                    "id": f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "type": inc_type,
                    "severity": inc_severity,
                    "source": inc_source,
                    "target": inc_target,
                    "description": inc_description,
                    "status": "Open",
                    "created": datetime.now().isoformat()
                })

if __name__ == "__main__":
    main()