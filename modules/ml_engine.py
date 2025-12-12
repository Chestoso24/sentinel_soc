import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

class CyberMLEngine:
    """
    Motor de Machine Learning para detección de intrusiones
    Usa Isolation Forest para anomalías y Random Forest para clasificación
    """
    
    def __init__(self):
        self.isolation_model = None
        self.classifier_model = None
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_columns = [
            'duration', 'src_bytes', 'dst_bytes', 'failed_logins',
            'num_compromised', 'count', 'srv_count', 'same_srv_rate'
        ]
        self.is_trained = False
        
    def prepare_features(self, df):
        """Prepara las características para el modelo"""
        X = df[self.feature_columns].copy()
        X = X.fillna(0)
        return X
    
    def train_anomaly_detector(self, df, contamination=0.2):
        """
        Entrena el modelo Isolation Forest
        contamination = porcentaje esperado de anomalías
        """
        X = self.prepare_features(df)
        X_scaled = self.scaler.fit_transform(X)
        
        self.isolation_model = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100,
            max_samples='auto'
        )
        
        self.isolation_model.fit(X_scaled)
        self.is_trained = True
        
        # Predecir en el dataset de entrenamiento
        predictions = self.isolation_model.predict(X_scaled)
        anomaly_scores = self.isolation_model.decision_function(X_scaled)
        
        return predictions, anomaly_scores
    
    def train_classifier(self, df):
        """
        Entrena un clasificador supervisado para tipos de ataque
        """
        X = self.prepare_features(df)
        y = self.label_encoder.fit_transform(df['attack_type'])
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        self.classifier_model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        
        self.classifier_model.fit(X_train_scaled, y_train)
        
        # Evaluar
        y_pred = self.classifier_model.predict(X_test_scaled)
        accuracy = (y_pred == y_test).mean()
        
        return accuracy, self.label_encoder.classes_
    
    def predict_anomaly(self, df):
        """
        Detecta anomalías en nuevos datos
        Retorna: -1 para anomalías, 1 para normal
        """
        if not self.is_trained:
            raise Exception("Modelo no entrenado. Ejecuta train_anomaly_detector primero.")
        
        X = self.prepare_features(df)
        X_scaled = self.scaler.transform(X)
        
        predictions = self.isolation_model.predict(X_scaled)
        scores = self.isolation_model.decision_function(X_scaled)
        
        return predictions, scores
    
    def get_risk_score(self, anomaly_score):
        """
        Convierte el score de anomalía a un nivel de riesgo 0-100
        """
        # anomaly_score: negativo = más anómalo
        # Convertimos a escala 0-100 donde 100 = máximo riesgo
        risk = (1 - (anomaly_score + 0.5)) * 100
        return np.clip(risk, 0, 100)
    
    def get_feature_importance(self):
        """
        Retorna la importancia de cada feature (si hay clasificador entrenado)
        """
        if self.classifier_model is None:
            return None
        
        importance = pd.DataFrame({
            'feature': self.feature_columns,
            'importance': self.classifier_model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        return importance