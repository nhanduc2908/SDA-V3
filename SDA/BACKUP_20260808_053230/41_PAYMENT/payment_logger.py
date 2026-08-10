\"\"\"
PAYMENT LOGGER - Log thanh toan
\"\"\"

from typing import Dict, Any, List
import logging
from datetime import datetime


class PaymentLogger:
    \"\"\"Log thanh toán\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._logs = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("PaymentLogger initialized")
        return True
    
    def log(self, event_type: str, data: Dict) -> bool:
        \"\"\"Ghi log\"\"\"
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'data': data
        }
        
        self._logs.append(log_entry)
        self.logger.info(f"Payment log: {event_type}")
        return True
    
    def log_payment(self, payment_id: str, amount: float, status: str, gateway: str) -> bool:
        \"\"\"Log thanh toán\"\"\"
        return self.log('payment', {
            'payment_id': payment_id,
            'amount': amount,
            'status': status,
            'gateway': gateway
        })
    
    def log_webhook(self, data: Dict) -> bool:
        \"\"\"Log webhook\"\"\"
        return self.log('webhook', data)
    
    def get_logs(self, event_type: str = None) -> List[Dict]:
        \"\"\"Lấy logs\"\"\"
        if event_type:
            return [l for l in self._logs if l['event_type'] == event_type]
        return self._logs
    
    def get_errors(self) -> List[Dict]:
        \"\"\"Lấy logs lỗi\"\"\"
        return [l for l in self._logs if l.get('data', {}).get('status') == 'failed']
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._logs)
        payments = len([l for l in self._logs if l['event_type'] == 'payment'])
        webhooks = len([l for l in self._logs if l['event_type'] == 'webhook'])
        
        return {
            'total_logs': total,
            'payments': payments,
            'webhooks': webhooks,
            'errors': len(self.get_errors())
        }
