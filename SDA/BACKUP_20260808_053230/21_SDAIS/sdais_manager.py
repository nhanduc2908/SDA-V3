\"\"\"
SDAIS MANAGER - Quan ly SDAIS chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class SDAISManager(metaclass=Singleton):
    \"\"\"Quản lý SDAIS tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._models = {}
        self._training_jobs = {}
        self._predictions = {}
        self.logger = logging.getLogger(__name__)
        
        # Performance metrics
        self._metrics = {
            'total_predictions': 0,
            'total_trainings': 0,
            'avg_accuracy': 0,
            'avg_response_time': 0
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo SDAIS Manager\"\"\"
        try:
            from .ai_engine import AIEngine
            from .ml_pipeline import MLPipeline
            from .model_manager import ModelManager
            from .nlp_engine import NPLEngine
            
            self.ai_engine = AIEngine()
            self.ml_pipeline = MLPipeline()
            self.model_manager = ModelManager()
            self.nlp_engine = NPLEngine()
            
            self.ai_engine.initialize()
            self.ml_pipeline.initialize()
            self.model_manager.initialize()
            self.nlp_engine.initialize()
            
            self._load_default_models()
            self._initialized = True
            self.logger.info("SDAIS Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize SDAIS Manager: {e}")
            return False
    
    def _load_default_models(self):
        \"\"\"Tải models mặc định\"\"\"
        self._models = {
            'document_classifier': {
                'type': 'classification',
                'algorithm': 'random_forest',
                'status': 'ready',
                'accuracy': 0.92,
                'version': '1.0.0'
            },
            'sentiment_analyzer': {
                'type': 'sentiment',
                'algorithm': 'lstm',
                'status': 'ready',
                'accuracy': 0.88,
                'version': '1.0.0'
            },
            'entity_extractor': {
                'type': 'ner',
                'algorithm': 'bert',
                'status': 'ready',
                'accuracy': 0.85,
                'version': '1.0.0'
            },
            'trend_forecaster': {
                'type': 'forecasting',
                'algorithm': 'xgboost',
                'status': 'ready',
                'accuracy': 0.89,
                'version': '1.0.0'
            }
        }
    
    def predict(self, model_name: str, data: Dict) -> Dict:
        \"\"\"Dự đoán với model\"\"\"
        if model_name not in self._models:
            return {'error': 'Model not found'}
        
        model = self._models[model_name]
        
        # Thực hiện dự đoán
        from .model_predictor import ModelPredictor
        predictor = ModelPredictor()
        result = predictor.predict(model, data)
        
        self._metrics['total_predictions'] += 1
        self.logger.info(f"Prediction made with {model_name}")
        
        return result
    
    def train(self, model_name: str, data: Dict, config: Dict) -> Dict:
        \"\"\"Huấn luyện model\"\"\"
        try:
            from .model_trainer import ModelTrainer
            trainer = ModelTrainer()
            result = trainer.train(model_name, data, config)
            
            self._metrics['total_trainings'] += 1
            self.logger.info(f"Training completed for {model_name}")
            
            return result
            
        except Exception as e:
            self.logger.error(f"Training failed: {e}")
            return {'error': str(e)}
    
    def analyze_text(self, text: str, analysis_type: str = "general") -> Dict:
        \"\"\"Phân tích văn bản\"\"\"
        return self.nlp_engine.analyze(text, analysis_type)
    
    def analyze_document(self, document: Dict) -> Dict:
        \"\"\"Phân tích tài liệu\"\"\"
        # Phân tích tổng hợp
        from .document_classifier import DocumentClassifier
        from .entity_extractor import EntityExtractor
        from .sentiment_analyzer import SentimentAnalyzer
        from .summarization import Summarization
        
        classifier = DocumentClassifier()
        entity_extractor = EntityExtractor()
        sentiment_analyzer = SentimentAnalyzer()
        summarizer = Summarization()
        
        text = document.get('content', '')
        
        return {
            'classification': classifier.classify(text),
            'entities': entity_extractor.extract(text),
            'sentiment': sentiment_analyzer.analyze(text),
            'summary': summarizer.summarize(text)
        }
    
    def get_models(self) -> Dict:
        \"\"\"Lấy danh sách models\"\"\"
        return self._models
    
    def get_metrics(self) -> Dict:
        \"\"\"Lấy metrics\"\"\"
        return self._metrics
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_models': len(self._models),
            'ready_models': len([m for m in self._models.values() if m.get('status') == 'ready']),
            'total_predictions': self._metrics['total_predictions'],
            'total_trainings': self._metrics['total_trainings'],
            'avg_accuracy': self._metrics['avg_accuracy']
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'sdais_manager': self._initialized,
            'ai_engine': hasattr(self, 'ai_engine'),
            'ml_pipeline': hasattr(self, 'ml_pipeline'),
            'model_manager': hasattr(self, 'model_manager'),
            'nlp_engine': hasattr(self, 'nlp_engine')
        }
