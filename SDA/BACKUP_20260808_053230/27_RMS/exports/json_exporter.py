\"\"\"
JSON Exporter
\"\"\"
import json
from typing import Dict, Any
import pandas as pd

class JSONExporter:
    def export(self, data: Dict, filename: str, options: Dict = None) -> str:
        export_data = {}
        for key, value in data.items():
            if isinstance(value, pd.DataFrame):
                export_data[key] = value.to_dict('records')
            else:
                export_data[key] = value
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, default=str)
        return filename
