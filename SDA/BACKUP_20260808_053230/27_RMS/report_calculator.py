\"\"\"
Report Calculator
\"\"\"
from typing import Dict, Any, Optional, List
import pandas as pd

class ReportCalculator:
    def __init__(self):
        self.formulas = {}
    
    def register_formula(self, name: str, formula: callable):
        self.formulas[name] = formula
    
    def calculate(self, data: Any, formula: str) -> float:
        if formula == 'sum':
            return self.sum(data)
        elif formula == 'average':
            return self.average(data)
        return 0
    
    def sum(self, data: Any) -> float:
        if isinstance(data, pd.DataFrame):
            return data.sum().sum()
        elif isinstance(data, list):
            return sum(data)
        return float(data)
    
    def average(self, data: Any) -> float:
        if isinstance(data, list):
            return sum(data) / len(data) if data else 0
        return float(data)
    
    def percentage(self, value: float, total: float) -> float:
        if total == 0:
            return 0
        return (value / total) * 100
