\"\"\"
FILE COMPRESSOR - Nen file
\"\"\"

from typing import Dict, Any, Optional, List
import logging
import zipfile
import tarfile
import gzip
import os


class FileCompressor:
    \"\"\"Nén file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileCompressor initialized")
        return True
    
    def compress_zip(self, file_paths: List[str], output_path: str) -> bool:
        \"\"\"Nén thành ZIP\"\"\"
        try:
            with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for file_path in file_paths:
                    if os.path.exists(file_path):
                        arcname = os.path.basename(file_path)
                        zipf.write(file_path, arcname)
            
            self.logger.info(f"Files compressed to ZIP: {output_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to compress ZIP: {e}")
            return False
    
    def compress_tar(self, file_paths: List[str], output_path: str) -> bool:
        \"\"\"Nén thành TAR\"\"\"
        try:
            with tarfile.open(output_path, 'w') as tarf:
                for file_path in file_paths:
                    if os.path.exists(file_path):
                        arcname = os.path.basename(file_path)
                        tarf.add(file_path, arcname)
            
            self.logger.info(f"Files compressed to TAR: {output_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to compress TAR: {e}")
            return False
    
    def compress_gzip(self, file_path: str, output_path: str) -> bool:
        \"\"\"Nén thành GZIP\"\"\"
        try:
            with open(file_path, 'rb') as f_in:
                with gzip.open(output_path, 'wb') as f_out:
                    f_out.writelines(f_in)
            
            self.logger.info(f"File compressed to GZIP: {output_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to compress GZIP: {e}")
            return False
    
    def get_supported_formats(self) -> List[str]:
        \"\"\"Lấy danh sách định dạng hỗ trợ\"\"\"
        return ['zip', 'tar', 'gz']
