\"\"\"
CSV Exporter
\"\"\"
from typing import Dict, Any
import pandas as pd

class CSVExporter:
    def export(self, data: Dict, filename: str, options: Dict = None) -> str:
        if 'data' in data and isinstance(data['data'], pd.DataFrame):
            data['data'].to_csv(filename, index=False, encoding='utf-8-sig')
        return filename
