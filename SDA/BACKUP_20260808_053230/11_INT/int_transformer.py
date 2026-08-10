\"\"\"
INT TRANSFORMER - Transformer du lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json
import re


class IntTransformer:
    \"\"\"Transformer dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._transformers = {}
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._transformers = {
            'upper': self._to_upper,
            'lower': self._to_lower,
            'trim': self._trim,
            'replace': self._replace,
            'default': self._set_default,
            'concat': self._concat,
            'substring': self._substring,
            'split': self._split,
            'join': self._join,
            'date_format': self._date_format,
            'number_format': self._number_format,
            'json_parse': self._json_parse,
            'json_stringify': self._json_stringify
        }
        self._initialized = True
        self.logger.info(\"IntTransformer initialized\")
        return True
    
    def transform(self, data: Any, transformations: List[Dict]) -> Any:
        \"\"\"Transform dữ liệu\"\"\"
        if isinstance(data, list):
            return [self._transform_item(item, transformations) for item in data]
        else:
            return self._transform_item(data, transformations)
    
    def _transform_item(self, item: Dict, transformations: List[Dict]) -> Dict:
        \"\"\"Transform một item\"\"\"
        result = item.copy()
        
        for trans in transformations:
            field = trans.get('field')
            transformer = trans.get('transformer')
            params = trans.get('params', {})
            
            if field in result and transformer in self._transformers:
                result[field] = self._transformers[transformer](
                    result[field],
                    params
                )
        
        return result
    
    def _to_upper(self, value: Any, params: Dict) -> Any:
        \"\"\"Chuyển thành chữ hoa\"\"\"
        if value:
            return str(value).upper()
        return value
    
    def _to_lower(self, value: Any, params: Dict) -> Any:
        \"\"\"Chuyển thành chữ thường\"\"\"
        if value:
            return str(value).lower()
        return value
    
    def _trim(self, value: Any, params: Dict) -> Any:
        \"\"\"Xóa khoảng trắng\"\"\"
        if value:
            return str(value).strip()
        return value
    
    def _replace(self, value: Any, params: Dict) -> Any:
        \"\"\"Thay thế\"\"\"
        old = params.get('old')
        new = params.get('new')
        if value and old is not None:
            return str(value).replace(old, new or '')
        return value
    
    def _set_default(self, value: Any, params: Dict) -> Any:
        \"\"\"Đặt giá trị mặc định\"\"\"
        if value is None or value == '':
            return params.get('default')
        return value
    
    def _concat(self, value: Any, params: Dict) -> Any:
        \"\"\"Nối chuỗi\"\"\"
        prefix = params.get('prefix', '')
        suffix = params.get('suffix', '')
        return f\"{prefix}{value}{suffix}\"
    
    def _substring(self, value: Any, params: Dict) -> Any:
        \"\"\"Lấy substring\"\"\"
        if value:
            start = params.get('start', 0)
            length = params.get('length')
            str_value = str(value)
            if length:
                return str_value[start:start+length]
            return str_value[start:]
        return value
    
    def _split(self, value: Any, params: Dict) -> Any:
        \"\"\"Split chuỗi\"\"\"
        if value:
            delimiter = params.get('delimiter', ',')
            index = params.get('index', 0)
            parts = str(value).split(delimiter)
            if index < len(parts):
                return parts[index]
        return value
    
    def _join(self, value: Any, params: Dict) -> Any:
        \"\"\"Join array\"\"\"
        if isinstance(value, list):
            delimiter = params.get('delimiter', ',')
            return delimiter.join(str(v) for v in value)
        return value
    
    def _date_format(self, value: Any, params: Dict) -> Any:
        \"\"\"Định dạng ngày\"\"\"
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
        \"\"\"Định dạng số\"\"\"
        try:
            decimals = params.get('decimals', 2)
            return f\"{float(value):,.{decimals}f}\"
        except:
            return value
    
    def _json_parse(self, value: Any, params: Dict) -> Any:
        \"\"\"Parse JSON\"\"\"
        try:
            return json.loads(str(value))
        except:
            return value
    
    def _json_stringify(self, value: Any, params: Dict) -> Any:
        \"\"\"Stringify JSON\"\"\"
        try:
            return json.dumps(value, ensure_ascii=False)
        except:
            return value
    
    def get_transformers(self) -> List[str]:
        \"\"\"Lấy danh sách transformers\"\"\"
        return list(self._transformers.keys())
