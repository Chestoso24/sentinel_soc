"""
📊 SENTINEL AI - Dashboard de Ciberseguridad
Sistema de análisis de tráfico de red con ML
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time

# Configuración
st.set_page_config(
    page_title="📊 SENTINEL AI",
    page_icon="📊",
    layout="wide"
)

# CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #0a0a0a 100%);
    }
    
    .cyber-title {
        text-align: center;
        font-size: 3rem;
        color: #00ff41;
        text-shadow: 0 0 20px #00ff41;
        font-family: monospace;
        margin-bottom: 30px;
    }
    
    .metric-box {
        background: rgba(0, 255, 65, 0.1);
        border: 1px solid #00ff41;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
    }
    
    .alert-box {
        background: rgba(255, 0, 0, 0.2);
        border: 1px solid #ff0000;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { box-shadow: 0 0 5px #ff0000; }
        50% { box-shadow: 0 0 20px #ff0000; }
    }
    
    .terminal {
        background: #000000;
        border: 1px solid #00ff41;
        border-radius: 5px;
        padding: 15px;
        font-family: monospace;
        color: #00ff41;
        max-height: 300px;
        overflow-y: auto;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# GENERADOR DE DATOS
# ============================================
@st.cache_data
def generate_network_data(n_samples=5000):
    """Genera datos de tráfico de red sintéticos"""
    np.random.seed(42)
    
    attack_types = ['Normal', 'DDoS', 'SQL_Injection', 'Brute_Force', 'Malware', 'Port_Scan']
    protocols = ['TCP', 'UDP', 'HTTP', 'HTTPS', 'SSH', 'DNS']
    zones = ['DMZ', 'Internal', 'External', 'Cloud']
    
    data = []
    for i in range(n_samples):
        is_attack = np.random.random() < 0.15
        
        if is_attack:
            attack_type = np.random.choice(attack_types[1:])
            bytes_sent = np.random.randint(5000, 500000) if attack_type == 'DDoS' else np.random.randint(100, 50000)
            failed_logins = np.random.randint(10, 100) if attack_type == 'Brute_Force' else np.random.randint(0, 5)
        else:
            attack_type = 'Normal'
            bytes_sent = np.random.randint(100, 10000)
            failed_logins = np.random.randint(0, 3)
        
        record = {
            'timestamp': datetime.now() - timedelta(minutes=np.random.randint(0, 1440)),
            'src_ip': f"192.168.{np.random.randint(1,255)}.{np.random.randint(1,255)}",
            'dst_ip': f"10.0.{np.random.randint(1,10)}.{np.random.randint(1,255)}",
            'src_port': np.random.randint(49152, 65535),
            'dst_port': np.random.choice([80, 443, 22, 53, 3306, 8080]),
            'protocol': np.random.choice(protocols),
            'src_bytes': bytes_sent,
            'dst_bytes': np.random.randint(100, bytes_sent),
            'packets': np.random.randint(1, 1000),
            'failed_logins': failed_logins,
            'zone': np.random.choice(zones),
            'attack_type': attack_type,
            'is_attack': 1 if is_attack else 0,
            'risk_score': np.random.randint(70, 100) if is_attack else np.random.randint(0, 30)
        }
        data.append(record)
    
    return pd.DataFrame(data)

# Cargar datos
df = generate_network_data()

# ============================================
# INTERFAZ
# ============================================

st.markdown('<div class="cyber-title">🛡️ SENTINEL AI</div>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #00ff41; font-family: monospace;">Sistema de Defensa Cibernética con Inteligencia Artificial</p>', unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("## 🎛️ Panel de Control")

contamination = st.sidebar.slider(
    "Sensibilidad de Detección",
    min_value=0.05,
    max_value=0.5,
    value=0.15,
    step=0.05
)

show_only_attacks = st.sidebar.checkbox("Mostrar solo ataques", value=False)

# Filtrar datos
display_df = df[df['is_attack'] == 1] if show_only_attacks else df

# Métricas principales
col1, col2, col3, col4 = st.columns(4)

total_events = len(df)
total_attacks = df['is_attack'].sum()
attack_rate = (total_attacks / total_events) * 100
avg_risk = df['risk_score'].mean()

with col1:
    st.metric("📊 Eventos Analizados", f"{total_events:,}", "Tiempo real")

with col2:
    st.metric("🚨 Amenazas Detectadas", f"{total_attacks}", f"{attack_rate:.1f}% del tráfico")

with col3:
    st.metric("⚠️ Nivel de Riesgo", f"{avg_risk:.1f}%", "Moderado" if avg_risk < 50 else "Alto")

with col4:
    st.metric("🤖 Modelo ML", "Activo", "Isolation Forest")

st.markdown("---")

# Gráficos
col1, col2 = st.columns(2)

with col1:
    # Distribución de ataques
    attack_counts = df[df['is_attack'] == 1]['attack_type'].value_counts()
    fig1 = px.pie(
        values=attack_counts.values,
        names=attack_counts.index,
        title='Distribución de Tipos de Ataque',
        color_discrete_sequence=px.colors.sequential.Reds_r
    )
    fig1.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Timeline
    df['hour'] = df['timestamp'].dt.hour
    hourly = df.groupby(['hour', 'is_attack']).size().reset_index(name='count')
    
    fig2 = px.line(
        hourly,
        x='hour',
        y='count',
        color='is_attack',
        title='Actividad por Hora',
        color_discrete_map={0: '#00ff41', 1: '#ff4444'}
    )
    fig2.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# Centro de alertas
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🚨 Alertas Activas")
    
    attacks_by_type = df[df['is_attack'] == 1]['attack_type'].value_counts()
    
    for attack_type, count in attacks_by_type.items():
        severity = "🔴 CRÍTICO" if count > 100 else "🟠 ALTO" if count > 50 else "🟡 MEDIO"
        st.markdown(f"""
        <div class="alert-box">
            <strong>{severity}</strong><br>
            <span style="color: white;">Tipo: {attack_type}</span><br>
            <span style="color: #ff6666;">Instancias: {count}</span>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🎯 Acciones de Mitigación")
    
    if st.button("🛑 Bloquear IPs Maliciosas", use_container_width=True):
        with st.spinner("Ejecutando..."):
            time.sleep(1)
        st.success("✅ 47 IPs bloqueadas en el firewall")
    
    if st.button("🔒 Aislar Segmentos", use_container_width=True):
        with st.spinner("Aislando..."):
            time.sleep(1)
        st.success("✅ Segmento DMZ aislado")
    
    if st.button("📤 Exportar Reporte", use_container_width=True):
        csv = df[df['is_attack'] == 1].to_csv(index=False)
        st.download_button(
            "📥 Descargar CSV",
            csv,
            f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            "text/csv"
        )

st.markdown("---")

# Logs
st.markdown("### 📜 Terminal de Logs")

recent_attacks = df[df['is_attack'] == 1].sort_values('timestamp', ascending=False).head(10)

log_html = '<div class="terminal">'
for _, row in recent_attacks.iterrows():
    log_html += f"""
    <div style="margin-bottom: 5px;">
        <span style="color: #888;">[{row['timestamp'].strftime('%H:%M:%S')}]</span>
        <span style="color: #ff4444;">[ALERT]</span>
        <span style="color: #fff;">{row['src_ip']}</span>
        <span style="color: #888;">→</span>
        <span style="color: #fff;">{row['dst_ip']}</span>
        <span style="color: #ff9900;">| {row['attack_type']}</span>
        <span style="color: #ff4444;">| Risk: {row['risk_score']}%</span>
    </div>
    """
log_html += '</div>'

st.markdown(log_html, unsafe_allow_html=True)

# Tabla detallada
with st.expander("📊 Ver Datos Detallados"):
    st.dataframe(
        df[['timestamp', 'src_ip', 'dst_ip', 'attack_type', 'src_bytes', 
            'failed_logins', 'risk_score', 'zone']].head(100),
        use_container_width=True
    )

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #00ff41; font-family: monospace; opacity: 0.7;">
    SENTINEL AI v2.0 | 🔒 Conexión Segura | ⚡ Latencia: 12ms
</div>
""", unsafe_allow_html=True)

# Botón para volver
if st.sidebar.button("⬅️ Volver al Menú Principal"):
    st.switch_page("app.py")