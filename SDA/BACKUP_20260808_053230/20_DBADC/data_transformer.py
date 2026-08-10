\"\"\"
DATA TRANSFORMER - Chuyen doi du lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re
from datetime import datetime


class DataTransformer:
    \"\"\"Chuyển đổi dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._transformers = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_transformers()
        self._initialized = True
        self.logger.info("DataTransformer initialized")
        return True
    
    def _load_transformers(self):
        \"\"\"Tải transformers\"\"\"
        self._transformers = {
            'clean': self._clean_field,
            'convert': self._convert_type,
            'format': self._format_field,
            'aggregate': self._aggregate_data,
            'filter': self._filter_rows,
            'join': self._join_data,
            'normalize': self._normalize_data,
            'validate': self._validate_data
        }
    
    def transform(self, data: List[Dict], transformations: List[Dict]) -> List[Dict]:
        \"\"\"Áp dụng các phép biến đổi\"\"\"
        result = data.copy()
        
        for transform in transformations:
            transformer_type = transform.get('type')
            transformer = self._transformers.get(transformer_type)
            
            if transformer:
                result = transformer(result, transform)
            else:
                self.logger.warning(f"Transformer {transformer_type} not found")
        
        return result
    
    def _clean_field(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Làm sạch field\"\"\"
        field = config.get('field')
        for item in data:
            if field in item:
                value = item[field]
                if isinstance(value, str):
                    item[field] = value.strip()
                elif value is None:
                    item[field] = ''
        return data
    
    def _convert_type(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Chuyển đổi kiểu dữ liệu\"\"\"
        field = config.get('field')
        target_type = config.get('target_type', 'string')
        
        for item in data:
            if field in item:
                value = item[field]
                try:
                    if target_type == 'integer':
                        item[field] = int(value) if value else 0
                    elif target_type == 'float':
                        item[field] = float(value) if value else 0.0
                    elif target_type == 'boolean':
                        item[field] = bool(value) if value else False
                    elif target_type == 'datetime':
                        item[field] = datetime.fromisoformat(value) if value else None
                except Exception as e:
                    self.logger.warning(f"Convert failed for {field}: {e}")
        return data
    
    def _format_field(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Định dạng field\"\"\"
        field = config.get('field')
        format_template = config.get('template', '{}')
        
        for item in data:
            if field in item:
                item[field] = format_template.format(item[field])
        return data
    
    def _aggregate_data(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Tổng hợp dữ liệu\"\"\"
        group_by = config.get('group_by')
        aggregates = config.get('aggregates', [])
        
        # Giả lập aggregation
        self.logger.info(f"Aggregating by {group_by}")
        return data
    
    def _filter_rows(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Lọc dòng dữ liệu\"\"\"
        field = config.get('field')
        operator = config.get('operator', 'eq')
        value = config.get('value')
        
        result = []
        for item in data:
            if field in item:
                if self._compare(item[field], operator, value):
                    result.append(item)
        return result
    
    def _compare(self, field_value, operator, value) -> bool:
        \"\"\"So sánh giá trị\"\"\"
        if operator == 'eq':
            return field_value == value
        elif operator == 'ne':
            return field_value != value
        elif operator == 'gt':
            return field_value > value
        elif operator == 'lt':
            return field_value < value
        elif operator == 'in':
            return field_value in value
        elif operator == 'contains':
            return value in str(field_value)
        return False
    
    def _join_data(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Join dữ liệu\"\"\"
        # Giả lập join
        return data
    
    def _normalize_data(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Chuẩn hóa dữ liệu\"\"\"
        # Giả lập normalize
        return data
    
    def _validate_data(self, data: List[Dict], config: Dict) -> List[Dict]:
        \"\"\"Xác thực dữ liệu\"\"\"
        # Giả lập validate
        return data
    
    def get_transformers(self) -> List[str]:
        \"\"\"Lấy danh sách transformers\"\"\"
        return list(self._transformers.keys())
