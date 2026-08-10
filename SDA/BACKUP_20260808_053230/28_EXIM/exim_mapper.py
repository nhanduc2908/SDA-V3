\"\"\"
EXIM MAPPER - Service mapping dữ liệu
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class EximMapper:
    \"\"\"Service mapping dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._transformers = {}
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._transformers = {
            'upper': lambda x, p: str(x).upper() if x else x,
            'lower': lambda x, p: str(x).lower() if x else x,
            'trim': lambda x, p: str(x).strip() if x else x,
            'replace': self._replace,
            'default': self._default,
            'concat': self._concat,
            'date_format': self._date_format,
            'number_format': self._number_format,
            'substring': self._substring,
            'split': self._split,
            'join': self._join
        }
        self._initialized = True
        self.logger.info(\"EximMapper initialized\")
        return True
    
    def map_data(self, data: List[Dict], mapping: Dict, transformations: List[Dict] = None) -> List[Dict]:
        \"\"\"Map dữ liệu\"\"\"
        mapped_data = []
        
        for row in data:
            mapped_row = {}
            
            # Apply mapping
            for source_field, target_field in mapping.items():
                if source_field in row:
                    mapped_row[target_field] = row[source_field]
            
            # Apply transformations
            if transformations:
                for trans in transformations:
                    field = trans.get('field')
                    transformer = trans.get('transformer')
                    params = trans.get('params', {})
                    
                    if field in mapped_row and transformer in self._transformers:
                        mapped_row[field] = self._transformers[transformer](
                            mapped_row[field], 
                            params
                        )
            
            mapped_data.append(mapped_row)
        
        return mapped_data
    
    def _replace(self, value: Any, params: Dict) -> Any:
        \"\"\"Replace value\"\"\"
        old = params.get('old')
        new = params.get('new')
        if old is not None and new is not None and value:
            return str(value).replace(old, new)
        return value
    
    def _default(self, value: Any, params: Dict) -> Any:
        \"\"\"Default value\"\"\"
        if value is None or value == '':
            return params.get('default')
        return value
    
    def _concat(self, value: Any, params: Dict) -> Any:
        \"\"\"Concatenate value\"\"\"
        prefix = params.get('prefix', '')
        suffix = params.get('suffix', '')
        return f\"{prefix}{value}{suffix}\"
    
    def _date_format(self, value: Any, params: Dict) -> Any:
        \"\"\"Format date\"\"\"
        if value:
            try:
                from datetime import datetime
                input_format = params.get('input_format', '%Y-%m-%d')
                output_format = params.get('output_format', '%d/%m/%Y')
                dt = datetime.strptime(str(value), input_format)
                return dt.strftime(output_format)
            except:
                return value
        return value
    
    def _number_format(self, value: Any, params: Dict) -> Any:
        \"\"\"Format number\"\"\"
        try:
            decimals = params.get('decimals', 2)
            return f\"{float(value):,.{decimals}f}\"
        except:
            return value
    
    def _substring(self, value: Any, params: Dict) -> Any:
        \"\"\"Substring\"\"\"
        if value:
            start = params.get('start', 0)
            length = params.get('length')
            str_value = str(value)
            if length:
                return str_value[start:start+length]
            return str_value[start:]
        return value
    
    def _split(self, value: Any, params: Dict) -> Any:
        \"\"\"Split value\"\"\"
        if value:
            delimiter = params.get('delimiter', ',')
            index = params.get('index', 0)
            parts = str(value).split(delimiter)
            if index < len(parts):
                return parts[index]
        return value
    
    def _join(self, value: Any, params: Dict) -> Any:
        \"\"\"Join values\"\"\"
        if isinstance(value, list):
            delimiter = params.get('delimiter', ',')
            return delimiter.join(str(v) for v in value)
        return value
    
    def create_mapping(self, source_fields: List[str], target_fields: List[str]) -> Dict:
        \"\"\"Tạo mapping\"\"\"
        mapping = {}
        for i, source in enumerate(source_fields):
            if i < len(target_fields):
                mapping[source] = target_fields[i]
        return mapping
