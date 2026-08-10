\"\"\"
DOCUMENT APPROVAL - Phe duyet tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class DocumentApproval:
    \"\"\"Quản lý phê duyệt tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._approvals = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DocumentApproval initialized")
        return True
    
    def submit_for_approval(self, document_id: str, data: Dict) -> Dict:
        \"\"\"Gửi phê duyệt\"\"\"
        approval = {
            'id': f"app_{document_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'document_id': document_id,
            'submitted_by': data.get('submitted_by', 'system'),
            'submitted_at': datetime.now().isoformat(),
            'approvers': data.get('approvers', []),
            'status': 'pending',
            'comments': []
        }
        
        self._approvals[approval['id']] = approval
        self.logger.info(f"Document submitted for approval: {document_id}")
        return approval
    
    def approve(self, approval_id: str, approver: str, comment: str = None) -> Optional[Dict]:
        \"\"\"Phê duyệt\"\"\"
        if approval_id not in self._approvals:
            return None
        
        approval = self._approvals[approval_id]
        approval['status'] = 'approved'
        approval['approved_by'] = approver
        approval['approved_at'] = datetime.now().isoformat()
        
        if comment:
            approval['comments'].append({
                'user': approver,
                'comment': comment,
                'timestamp': datetime.now().isoformat()
            })
        
        self.logger.info(f"Document approved: {approval_id}")
        return approval
    
    def reject(self, approval_id: str, approver: str, reason: str) -> Optional[Dict]:
        \"\"\"Từ chối\"\"\"
        if approval_id not in self._approvals:
            return None
        
        approval = self._approvals[approval_id]
        approval['status'] = 'rejected'
        approval['rejected_by'] = approver
        approval['rejected_at'] = datetime.now().isoformat()
        approval['rejection_reason'] = reason
        
        self.logger.info(f"Document rejected: {approval_id}")
        return approval
    
    def get_approval_status(self, document_id: str) -> Dict:
        \"\"\"Lấy trạng thái phê duyệt\"\"\"
        for approval in self._approvals.values():
            if approval['document_id'] == document_id:
                return {
                    'status': approval['status'],
                    'approvers': approval.get('approvers', []),
                    'submitted_at': approval.get('submitted_at')
                }
        return {'status': 'not_submitted'}
    
    def get_pending_approvals(self) -> List[Dict]:
        \"\"\"Lấy danh sách phê duyệt đang chờ\"\"\"
        return [a for a in self._approvals.values() if a['status'] == 'pending']
    
    def get_approval_history(self, document_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử phê duyệt\"\"\"
        history = []
        for approval in self._approvals.values():
            if approval['document_id'] == document_id:
                history.append(approval)
        return history
