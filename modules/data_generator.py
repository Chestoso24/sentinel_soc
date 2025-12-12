import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class NetworkDataGenerator:
    """
    Genera datos de tráfico de red simulados
    basados en el formato del dataset KDD Cup 99
    """
    
    def __init__(self, n_samples=1000):
        self.n_samples = n_samples
        self.attack_types = ['normal', 'ddos', 'portscan', 'bruteforce', 'malware']
        self.protocols = ['tcp', 'udp', 'icmp']
        self.services = ['http', 'https', 'ftp', 'ssh', 'smtp', 'dns']
        
    def generate_dataset(self):
        np.random.seed(42)
        
        # Porcentajes: 70% normal, 30% ataques
        n_normal = int(self.n_samples * 0.7)
        n_attacks = self.n_samples - n_normal
        
        # === TRÁFICO NORMAL ===
        normal_data = {
            'duration': np.random.exponential(10, n_normal),
            'src_bytes': np.random.normal(500, 200, n_normal),
            'dst_bytes': np.random.normal(2000, 500, n_normal),
            'failed_logins': np.zeros(n_normal),
            'num_compromised': np.zeros(n_normal),
            'root_shell': np.zeros(n_normal),
            'num_file_creations': np.random.poisson(1, n_normal),
            'count': np.random.normal(20, 5, n_normal),
            'srv_count': np.random.normal(10, 3, n_normal),
            'same_srv_rate': np.random.uniform(0.8, 1.0, n_normal),
            'attack_type': ['normal'] * n_normal
        }
        
        # === TRÁFICO DE ATAQUE ===
        attack_data = {
            'duration': np.random.exponential(0.5, n_attacks),  # Muy corto (DDoS)
            'src_bytes': np.random.exponential(5000, n_attacks),  # Muchos bytes
            'dst_bytes': np.random.normal(100, 50, n_attacks),  # Pocos de vuelta
            'failed_logins': np.random.poisson(5, n_attacks),  # Intentos fallidos
            'num_compromised': np.random.poisson(2, n_attacks),
            'root_shell': np.random.binomial(1, 0.3, n_attacks),
            'num_file_creations': np.random.poisson(10, n_attacks),
            'count': np.random.exponential(200, n_attacks),  # Muchas conexiones
            'srv_count': np.random.exponential(100, n_attacks),
            'same_srv_rate': np.random.uniform(0.0, 0.3, n_attacks),
            'attack_type': np.random.choice(['ddos', 'portscan', 'bruteforce', 'malware'], n_attacks)
        }
        
        # Combinar datasets
        df_normal = pd.DataFrame(normal_data)
        df_attack = pd.DataFrame(attack_data)
        df = pd.concat([df_normal, df_attack], ignore_index=True)
        
        # Añadir metadatos
        df['protocol'] = np.random.choice(self.protocols, self.n_samples)
        df['service'] = np.random.choice(self.services, self.n_samples)
        df['timestamp'] = [datetime.now() - timedelta(minutes=i) for i in range(self.n_samples)]
        
        # Generar IPs aleatorias
        df['src_ip'] = [f"192.168.{np.random.randint(1,255)}.{np.random.randint(1,255)}" 
                        for _ in range(self.n_samples)]
        df['dst_ip'] = [f"10.0.{np.random.randint(1,10)}.{np.random.randint(1,255)}" 
                        for _ in range(self.n_samples)]
        
        # Coordenadas geográficas para visualización 3D
        # Simulamos un campus de red con diferentes zonas
        zones = {
            'datacenter': (37.7749, -122.4194),
            'office_north': (37.7849, -122.4094),
            'office_south': (37.7649, -122.4294),
            'dmz': (37.7749, -122.4094),
            'external': (37.7549, -122.4394)
        }
        
        zone_names = list(zones.keys())
        df['zone'] = np.random.choice(zone_names, self.n_samples)
        df['lat'] = df['zone'].apply(lambda z: zones[z][0] + np.random.normal(0, 0.002))
        df['lon'] = df['zone'].apply(lambda z: zones[z][1] + np.random.normal(0, 0.002))
        
        # Mezclar el dataset
        df = df.sample(frac=1).reset_index(drop=True)
        
        # Asegurar valores positivos
        numeric_cols = ['duration', 'src_bytes', 'dst_bytes', 'failed_logins', 
                       'num_compromised', 'count', 'srv_count']
        for col in numeric_cols:
            df[col] = df[col].abs()
        
        return df
    
    def generate_realtime_event(self):
        """Genera un evento único en tiempo real"""
        is_attack = np.random.random() < 0.3
        
        if is_attack:
            event = {
                'duration': np.random.exponential(0.5),
                'src_bytes': np.random.exponential(5000),
                'dst_bytes': np.random.normal(100, 50),
                'failed_logins': np.random.poisson(5),
                'count': np.random.exponential(200),
                'attack_type': np.random.choice(['ddos', 'portscan', 'bruteforce'])
            }
        else:
            event = {
                'duration': np.random.exponential(10),
                'src_bytes': np.random.normal(500, 200),
                'dst_bytes': np.random.normal(2000, 500),
                'failed_logins': 0,
                'count': np.random.normal(20, 5),
                'attack_type': 'normal'
            }
        
        event['timestamp'] = datetime.now()
        event['src_ip'] = f"192.168.{np.random.randint(1,255)}.{np.random.randint(1,255)}"
        
        return event