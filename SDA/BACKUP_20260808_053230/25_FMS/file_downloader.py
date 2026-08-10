\"\"\"
FILE DOWNLOADER - Download file
\"\"\"

from typing import Dict, Any, Optional
import logging
import os
import mimetypes
from datetime import datetime


class FileDownloader:
    \"\"\"Download file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileDownloader initialized")
        return True
    
    def download(self, file_id: str, file_data: Dict) -> Optional[bytes]:
        \"\"\"Download file\"\"\"
        file_path = file_data.get('path')
        
        if not file_path or not os.path.exists(file_path):
            self.logger.error(f"File not found: {file_path}")
            return None
        
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
            
            self.logger.info(f"File downloaded: {file_id}")
            return content
            
        except Exception as e:
            self.logger.error(f"Failed to download file: {e}")
            return None
    
    def get_download_info(self, file_data: Dict) -> Dict:
        \"\"\"Lấy thông tin download\"\"\"
        file_path = file_data.get('path')
        
        if not file_path or not os.path.exists(file_path):
            return {'error': 'File not found'}
        
        mime_type, _ = mimetypes.guess_type(file_path)
        
        return {
            'filename': file_data.get('name', ''),
            'size': os.path.getsize(file_path),
            'mime_type': mime_type or 'application/octet-stream',
            'last_modified': datetime.fromtimestamp(os.path.getmtime(file_path)).isoformat()
        }
    
    def stream_download(self, file_data: Dict, chunk_size: int = 8192):
        \"\"\"Stream download\"\"\"
        file_path = file_data.get('path')
        
        if not file_path or not os.path.exists(file_path):
            return None
        
        try:
            with open(file_path, 'rb') as f:
                while True:
                    chunk = f.read(chunk_size)
                    if not chunk:
                        break
                    yield chunk
            
            self.logger.info(f"File streamed: {file_data.get('id')}")
            
        except Exception as e:
            self.logger.error(f"Failed to stream file: {e}")
            return None
