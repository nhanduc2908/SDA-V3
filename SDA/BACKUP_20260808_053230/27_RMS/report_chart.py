\"\"\"
Report Chart
\"\"\"
from typing import Dict, List, Optional
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import io
import base64

class ReportChart:
    def __init__(self):
        self.chart_types = ['bar', 'line', 'pie', 'scatter']
    
    def create_chart(self, data: Dict, chart_type: str, options: Dict) -> str:
        fig, ax = plt.subplots(figsize=(10, 6))
        df = pd.DataFrame(data)
        ax.bar(df.columns, df.iloc[0])
        ax.set_title(options.get('title', 'Chart'))
        
        buf = io.BytesIO()
        fig.savefig(buf, format='png', bbox_inches='tight')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close(fig)
        return f\"data:image/png;base64,{img_base64}\"
