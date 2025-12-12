import pydeck as pdk
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

class CyberVisualizer:
    """
    Clase para generar visualizaciones 3D del tráfico de red
    """
    
    def __init__(self):
        self.map_style = "mapbox://styles/mapbox/dark-v10"
        
    def create_3d_network_map(self, df, height_col='src_bytes', color_by_anomaly=True):
        """
        Crea un mapa 3D con columnas representando el tráfico
        """
        viz_df = df.copy()
        
        # Normalizar altura
        max_height = viz_df[height_col].max()
        viz_df['elevation'] = (viz_df[height_col] / max_height) * 500
        
        # Colores basados en anomalía o tipo de ataque
        if color_by_anomaly and 'anomaly' in viz_df.columns:
            viz_df['color_r'] = viz_df['anomaly'].apply(lambda x: 255 if x == -1 else 0)
            viz_df['color_g'] = viz_df['anomaly'].apply(lambda x: 0 if x == -1 else 200)
            viz_df['color_b'] = viz_df['anomaly'].apply(lambda x: 0 if x == -1 else 100)
        else:
            # Color por tipo de ataque
            color_map = {
                'normal': [0, 200, 100],
                'ddos': [255, 0, 0],
                'portscan': [255, 165, 0],
                'bruteforce': [255, 0, 255],
                'malware': [139, 0, 0]
            }
            viz_df['color_r'] = viz_df['attack_type'].apply(lambda x: color_map.get(x, [100,100,100])[0])
            viz_df['color_g'] = viz_df['attack_type'].apply(lambda x: color_map.get(x, [100,100,100])[1])
            viz_df['color_b'] = viz_df['attack_type'].apply(lambda x: color_map.get(x, [100,100,100])[2])
        
        # Capa de columnas 3D
        column_layer = pdk.Layer(
            "ColumnLayer",
            data=viz_df,
            get_position=["lon", "lat"],
            get_elevation="elevation",
            elevation_scale=1,
            radius=30,
            get_fill_color=["color_r", "color_g", "color_b", 200],
            pickable=True,
            auto_highlight=True,
        )
        
        # Capa de puntos base (brillo)
        scatter_layer = pdk.Layer(
            "ScatterplotLayer",
            data=viz_df,
            get_position=["lon", "lat"],
            get_radius=50,
            get_fill_color=["color_r", "color_g", "color_b", 100],
            pickable=False,
        )
        
        # Vista inicial
        view_state = pdk.ViewState(
            latitude=viz_df['lat'].mean(),
            longitude=viz_df['lon'].mean(),
            zoom=13,
            pitch=60,
            bearing=30
        )
        
        # Tooltip con información
        tooltip = {
            "html": """
            <div style="background: rgba(0,0,0,0.8); padding: 10px; border-radius: 5px;">
                <b style="color: #00ff41;">IP Origen:</b> {src_ip}<br>
                <b style="color: #00ff41;">IP Destino:</b> {dst_ip}<br>
                <b style="color: #00ff41;">Bytes:</b> {src_bytes:.0f}<br>
                <b style="color: #00ff41;">Tipo:</b> {attack_type}<br>
                <b style="color: #00ff41;">Zona:</b> {zone}
            </div>
            """,
            "style": {"color": "white"}
        }
        
        deck = pdk.Deck(
            layers=[scatter_layer, column_layer],
            initial_view_state=view_state,
            tooltip=tooltip,
            map_style=self.map_style
        )
        
        return deck
    
    def create_hexagon_heatmap(self, df):
        """
        Crea un mapa de calor hexagonal 3D
        """
        hex_layer = pdk.Layer(
            "HexagonLayer",
            data=df,
            get_position=["lon", "lat"],
            radius=100,
            elevation_scale=4,
            elevation_range=[0, 1000],
            extruded=True,
            pickable=True,
            coverage=0.8,
            colorRange=[
                [65, 182, 196],
                [127, 205, 187],
                [199, 233, 180],
                [237, 248, 177],
                [255, 255, 204],
                [255, 237, 160],
                [254, 217, 118],
                [254, 178, 76],
                [253, 141, 60],
                [252, 78, 42],
                [227, 26, 28],
                [189, 0, 38]
            ]
        )
        
        view_state = pdk.ViewState(
            latitude=df['lat'].mean(),
            longitude=df['lon'].mean(),
            zoom=12,
            pitch=50,
            bearing=0
        )
        
        return pdk.Deck(
            layers=[hex_layer],
            initial_view_state=view_state,
            map_style=self.map_style
        )
    
    def create_arc_connections(self, df):
        """
        Crea arcos 3D mostrando conexiones entre origen y destino
        """
        # Crear datos de conexiones
        arc_data = df.copy()
        
        # Destino aleatorio dentro de la red
        arc_data['target_lat'] = arc_data['lat'] + np.random.normal(0, 0.01, len(arc_data))
        arc_data['target_lon'] = arc_data['lon'] + np.random.normal(0, 0.01, len(arc_data))
        
        # Color basado en si es ataque
        if 'anomaly' in arc_data.columns:
            arc_data['source_color'] = arc_data['anomaly'].apply(
                lambda x: [255, 0, 0, 200] if x == -1 else [0, 255, 100, 150]
            )
            arc_data['target_color'] = arc_data['anomaly'].apply(
                lambda x: [255, 100, 0, 200] if x == -1 else [0, 200, 255, 150]
            )
        
        arc_layer = pdk.Layer(
            "ArcLayer",
            data=arc_data,
            get_source_position=["lon", "lat"],
            get_target_position=["target_lon", "target_lat"],
            get_source_color="source_color",
            get_target_color="target_color",
            get_width=2,
            pickable=True,
        )
        
        view_state = pdk.ViewState(
            latitude=arc_data['lat'].mean(),
            longitude=arc_data['lon'].mean(),
            zoom=12,
            pitch=45,
            bearing=0
        )
        
        return pdk.Deck(
            layers=[arc_layer],
            initial_view_state=view_state,
            map_style=self.map_style
        )
    
    def create_risk_gauge(self, risk_score):
        """
        Crea un indicador de riesgo estilo velocímetro
        """
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=risk_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Nivel de Amenaza", 'font': {'size': 24, 'color': '#00ff41'}},
            delta={'reference': 50, 'increasing': {'color': "red"}, 'decreasing': {'color': "green"}},
            gauge={
                'axis': {'range': [0, 100], 'tickcolor': "#00ff41"},
                'bar': {'color': "#ff4444" if risk_score > 70 else "#ffaa00" if risk_score > 40 else "#00ff41"},
                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 2,
                'bordercolor': "#00ff41",
                'steps': [
                    {'range': [0, 40], 'color': 'rgba(0, 255, 65, 0.3)'},
                    {'range': [40, 70], 'color': 'rgba(255, 170, 0, 0.3)'},
                    {'range': [70, 100], 'color': 'rgba(255, 68, 68, 0.3)'}
                ],
                'threshold': {
                    'line': {'color': "white", 'width': 4},
                    'thickness': 0.75,
                    'value': risk_score
                }
            }
        ))
        
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={'color': "#00ff41", 'family': "Courier New"},
            height=300
        )
        
        return fig
    
    def create_attack_timeline(self, df):
        """
        Crea una línea de tiempo de ataques
        """
        if 'timestamp' not in df.columns:
            return None
        
        # Agrupar por tiempo y tipo
        df['minute'] = pd.to_datetime(df['timestamp']).dt.floor('1min')
        timeline = df.groupby(['minute', 'attack_type']).size().reset_index(name='count')
        
        fig = px.area(
            timeline, 
            x='minute', 
            y='count', 
            color='attack_type',
            color_discrete_map={
                'normal': '#00ff41',
                'ddos': '#ff0000',
                'portscan': '#ff9900',
                'bruteforce': '#ff00ff',
                'malware': '#8b0000'
            }
        )
        
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={'color': "#00ff41"},
            xaxis={'gridcolor': 'rgba(0,255,65,0.1)'},
            yaxis={'gridcolor': 'rgba(0,255,65,0.1)'},
            legend={'bgcolor': 'rgba(0,0,0,0.5)'}
        )
        
        return fig