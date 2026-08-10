\"\"\"
Report Table
\"\"\"
from typing import List, Dict, Any, Optional
import pandas as pd

class ReportTable:
    def __init__(self):
        self.columns = []
        self.data = []
        self.df = None
    
    def set_data(self, data: List[Dict]):
        self.data = data
        self.df = pd.DataFrame(data)
    
    def set_columns(self, columns: List[Dict]):
        self.columns = columns
    
    def render_html(self) -> str:
        if self.df is not None and not self.df.empty:
            return self.df.to_html()
        return \"<p>No data available</p>\"
    
    def render_df(self) -> pd.DataFrame:
        return self.df
