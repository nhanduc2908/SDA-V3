\"\"\"
PO COMPILER - Bien dich PO
\"\"\"

from typing import Dict, Any, List
import logging


class POCompiler:
    \"\"\"Biên dịch PO\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("POCompiler initialized")
        return True
    
    def compile(self, translations: Dict[str, str]) -> str:
        \"\"\"Biên dịch sang PO\"\"\"
        output = []
        output.append('msgid ""')
        output.append('msgstr ""')
        output.append('"MIME-Version: 1.0\\n"')
        output.append('"Content-Type: text/plain; charset=UTF-8\\n"')
        output.append('"Content-Transfer-Encoding: 8bit\\n"')
        output.append('')
        
        for key, value in translations.items():
            output.append(f'msgid "{key}"')
            output.append(f'msgstr "{value}"')
            output.append('')
        
        return '\n'.join(output)
    
    def parse(self, content: str) -> Dict[str, str]:
        \"\"\"Parse PO\"\"\"
        translations = {}
        lines = content.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i].strip()
            if line.startswith('msgid "'):
                msgid = line.replace('msgid "', '').rstrip('"')
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('msgstr'):
                    msgid += '\\n' + lines[i].strip()
                    i += 1
                
                if i < len(lines):
                    msgstr_line = lines[i].strip()
                    if msgstr_line.startswith('msgstr "'):
                        msgstr = msgstr_line.replace('msgstr "', '').rstrip('"')
                        i += 1
                        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith('msgid'):
                            if lines[i].strip().startswith('"'):
                                msgstr += '\\n' + lines[i].strip().strip('"')
                            i += 1
                        translations[msgid] = msgstr
            i += 1
        
        return translations
