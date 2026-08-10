\"\"\"
Report Filter
\"\"\"
from typing import List, Dict, Any, Optional
import pandas as pd

class ReportFilter:
    def __init__(self):
        self.filters = {}
        self.operators = ['eq', 'gt', 'lt', 'gte', 'lte', 'in', 'contains']
    
    def add_filter(self, field: str, operator: str, value: Any) -> bool:
        if operator not in self.operators:
            return False
        self.filters[field] = {'operator': operator, 'value': value}
        return True
    
    def remove_filter(self, field: str) -> bool:
        if field in self.filters:
            del self.filters[field]
            return True
        return False
    
    def apply(self, data: Any) -> Any:
        if isinstance(data, pd.DataFrame):
            result = data.copy()
            for field, filter_info in self.filters.items():
                if field in result.columns:
                    op = filter_info['operator']
                    value = filter_info['value']
                    if op == 'eq':
                        result = result[result[field] == value]
                    elif op == 'gt':
                        result = result[result[field] > value]
                    elif op == 'lt':
                        result = result[result[field] < value]
            return result
        return data
    
    def reset(self):
        self.filters = {}
