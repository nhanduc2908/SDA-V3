\"\"\"
CSV Export
\"\"\"
from typing import Dict, Any
import pandas as pd

class CSVExport:
    def __init__(self):
        self.encoding = 'utf-8-sig'
    
    def export(self, data: Dict, filename: str, options: Dict = None) -> str:
        if 'data' in data:
            if isinstance(data['data'], pd.DataFrame):
                data['data'].to_csv(filename, index=False, encoding=self.encoding)
        return filename
