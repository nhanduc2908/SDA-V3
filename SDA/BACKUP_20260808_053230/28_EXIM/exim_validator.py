\"\"\"
EXIM VALIDATOR - Service validate dữ liệu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class EximValidator:
    \"\"\"Service validate dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._validators = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._validators = {
            'required': self._validate_required,
            'type': self._validate_type,
            'min': self._validate_min,
            'max': self._validate_max,
            'min_length': self._validate_min_length,
            'max_length': self._validate_max_length,
            'pattern': self._validate_pattern,
            'email': self._validate_email,
            'phone': self._validate_phone,
            'url': self._validate_url,
            'range': self._validate_range,
            'in': self._validate_in,
            'unique': self._validate_unique,
            'custom': self._validate_custom
        }
        self._initialized = True
        self.logger.info(\"EximValidator initialized\")
        return True
    
    def validate(self, data: List[Dict], rules: List[Dict]) -> Dict:
        \"\"\"Validate dữ liệu\"\"\"
        errors = []
        valid_data = []
        skipped_data = []
        
        for row_index, row in enumerate(data):
            row_errors = []
            
            for rule in rules:
                field = rule.get('field')
                validator = rule.get('validator')
                value = row.get(field)
                
                if validator in self._validators:
                    result = self._validators[validator](value, rule)
                    if not result['valid']:
                        row_errors.append({
                            'field': field,
                            'error': result['message'],
                            'value': value
                        })
            
            if row_errors:
                errors.append({
                    'row': row_index,
                    'errors': row_errors
                })
                if rule.get('skip_invalid', False):
                    skipped_data.append(row)
            else:
                valid_data.append(row)
        
        return {
            'valid_data': valid_data,
            'skipped_data': skipped_data,
            'errors': errors,
            'total_rows': len(data),
            'valid_rows': len(valid_data),
            'error_rows': len(errors),
            'skipped_rows': len(skipped_data)
        }
    
    def _validate_required(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate required\"\"\"
        if value is None or value == '' or value == []:
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' is required\"}
        return {'valid': True}
    
    def _validate_type(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate type\"\"\"
        expected_type = rule.get('type')
        
        if expected_type == 'int':
            try:
                int(value)
                return {'valid': True}
            except:
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be integer\"}
        
        if expected_type == 'float':
            try:
                float(value)
                return {'valid': True}
            except:
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be number\"}
        
        if expected_type == 'bool':
            if value in ['true', 'false', 'True', 'False', '1', '0', True, False]:
                return {'valid': True}
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be boolean\"}
        
        if expected_type == 'date':
            try:
                from datetime import datetime
                datetime.strptime(value, rule.get('date_format', '%Y-%m-%d'))
                return {'valid': True}
            except:
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be date\"}
        
        return {'valid': True}
    
    def _validate_min(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate min\"\"\"
        try:
            if float(value) < rule.get('min'):
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be >= {rule.get('min')}\"}
            return {'valid': True}
        except:
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' is not a number\"}
    
    def _validate_max(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate max\"\"\"
        try:
            if float(value) > rule.get('max'):
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be <= {rule.get('max')}\"}
            return {'valid': True}
        except:
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' is not a number\"}
    
    def _validate_min_length(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate min length\"\"\"
        if len(str(value)) < rule.get('min_length'):
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' must have at least {rule.get('min_length')} characters\"}
        return {'valid': True}
    
    def _validate_max_length(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate max length\"\"\"
        if len(str(value)) > rule.get('max_length'):
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' must not exceed {rule.get('max_length')} characters\"}
        return {'valid': True}
    
    def _validate_pattern(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate pattern\"\"\"
        pattern = rule.get('pattern')
        try:
            if re.match(pattern, str(value)):
                return {'valid': True}
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' does not match pattern\"}
        except:
            return {'valid': False, 'message': f\"Invalid pattern for field '{rule.get('field')}'\"}
    
    def _validate_email(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate email\"\"\"
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, str(value)):
            return {'valid': True}
        return {'valid': False, 'message': f\"Field '{rule.get('field')}' is not a valid email\"}
    
    def _validate_phone(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate phone\"\"\"
        pattern = r'^[0-9]{10,15}$'
        if re.match(pattern, str(value)):
            return {'valid': True}
        return {'valid': False, 'message': f\"Field '{rule.get('field')}' is not a valid phone number\"}
    
    def _validate_url(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate URL\"\"\"
        pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$'
        if re.match(pattern, str(value)):
            return {'valid': True}
        return {'valid': False, 'message': f\"Field '{rule.get('field')}' is not a valid URL\"}
    
    def _validate_range(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate range\"\"\"
        try:
            val = float(value)
            min_val = rule.get('min')
            max_val = rule.get('max')
            
            if min_val is not None and val < min_val:
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be >= {min_val}\"}
            if max_val is not None and val > max_val:
                return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be <= {max_val}\"}
            return {'valid': True}
        except:
            return {'valid': False, 'message': f\"Field '{rule.get('field')}' is not a number\"}
    
    def _validate_in(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate in list\"\"\"
        allowed_values = rule.get('values', [])
        if str(value) in [str(v) for v in allowed_values]:
            return {'valid': True}
        return {'valid': False, 'message': f\"Field '{rule.get('field')}' must be one of: {', '.join(allowed_values)}\"}
    
    def _validate_unique(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate unique\"\"\"
        # Giả lập check unique
        return {'valid': True}
    
    def _validate_custom(self, value: Any, rule: Dict) -> Dict:
        \"\"\"Validate custom\"\"\"
        if 'function' in rule:
            try:
                result = rule['function'](value)
                if result:
                    return {'valid': True}
                return {'valid': False, 'message': rule.get('message', 'Custom validation failed')}
            except:
                return {'valid': False, 'message': 'Custom validation failed'}
        return {'valid': True}
