\"\"\"
Report Group
\"\"\"
from typing import List, Dict, Any, Optional
import pandas as pd

class ReportGroup:
    def __init__(self):
        self.groups = []
        self.aggregations = {}
    
    def add_group(self, field: str, alias: Optional[str] = None):
        self.groups.append({'field': field, 'alias': alias or field})
    
    def add_aggregation(self, field: str, agg_func: str, alias: Optional[str] = None):
        self.aggregations[field] = {
            'func': agg_func,
            'alias': alias or f\"{field}_{agg_func}\"
        }
    
    def apply(self, data: Any) -> Dict:
        if isinstance(data, pd.DataFrame):
            group_fields = [g['field'] for g in self.groups]
            agg_dict = {field: info['func'] for field, info in self.aggregations.items()}
            if agg_dict:
                result = data.groupby(group_fields).agg(agg_dict).reset_index()
            else:
                result = data.groupby(group_fields).size().reset_index(name='count')
            return {'data': result}
        return {'data': data}
