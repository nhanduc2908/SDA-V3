\"\"\"
FILE EXTRACTOR - Giai nen file
\"\"\"

from typing import Dict, Any, Optional, List
import logging
import zipfile
import tarfile
import gzip
import os


class FileExtractor:
    \"\"\"Giải nén file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileExtractor initialized")
        return True
    
    def extract_zip(self, zip_path: str, extract_to: str) -> bool:
        \"\"\"Giải nén ZIP\"\"\"
        try:
            os.makedirs(extract_to, exist_ok=True)
            
            with zipfile.ZipFile(zip_path, 'r') as zipf:
                zipf.extractall(extract_to)
            
            self.logger.info(f"ZIP extracted to: {extract_to}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to extract ZIP: {e}")
            return False
    
    def extract_tar(self, tar_path: str, extract_to: str) -> bool:
        \"\"\"Giải nén TAR\"\"\"
        try:
            os.makedirs(extract_to, exist_ok=True)
            
            with tarfile.open(tar_path, 'r') as tarf:
                tarf.extractall(extract_to)
            
            self.logger.info(f"TAR extracted to: {extract_to}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to extract TAR: {e}")
            return False
    
    def extract_gzip(self, gz_path: str, output_path: str) -> bool:
        \"\"\"Giải nén GZIP\"\"\"
        try:
            with gzip.open(gz_path, 'rb') as f_in:
                with open(output_path, 'wb') as f_out:
                    f_out.write(f_in.read())
            
            self.logger.info(f"GZIP extracted to: {output_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to extract GZIP: {e}")
            return False
    
    def get_supported_formats(self) -> List[str]:
        \"\"\"Lấy danh sách định dạng hỗ trợ\"\"\"
        return ['zip', 'tar', 'gz']
