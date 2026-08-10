from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import platform
import psutil
import requests
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from concurrent.futures import ThreadPoolExecutor, as_completed


# ============================================================
# SDA KEY - FULL 44 SYSTEM CONNECTIVITY SCANNER
# VERSION: 2.0.0
# ============================================================

ROOT = Path(__file__).resolve().parent

# Thư mục logs
LOG_DIR = ROOT / "LOGS" / "KEY_TEST"
LOG_DIR.mkdir(parents=True, exist_ok=True)

TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")

JSON_REPORT = LOG_DIR / f"KEY_FULL_{TIMESTAMP}.json"
TXT_REPORT = LOG_DIR / f"KEY_FULL_{TIMESTAMP}.txt"
HTML_REPORT = LOG_DIR / f"KEY_FULL_{TIMESTAMP}.html"

# ============================================================
# CẤU HÌNH HỆ THỐNG 44 SDA
# ============================================================

SYSTEMS = {
    "01": {"name": "CORE", "port": 8000, "desc": "Core Engine"},
    "02": {"name": "DATABASE", "port": 5432, "desc": "Database Service"},
    "03": {"name": "API", "port": 8080, "desc": "REST API Gateway"},
    "04": {"name": "SHARED", "port": 0, "desc": "Shared Libraries"},
    "05": {"name": "CONFIG", "port": 0, "desc": "Configuration Service"},
    "06": {"name": "GUI", "port": 3000, "desc": "Desktop GUI"},
    "07": {"name": "WUI", "port": 3001, "desc": "Web UI"},
    "08": {"name": "DASHBOARD", "port": 3002, "desc": "Analytics Dashboard"},
    "09": {"name": "MOBILE", "port": 3003, "desc": "Mobile API"},
    "10": {"name": "HUB", "port": 8001, "desc": "Service Hub"},
    "11": {"name": "INT", "port": 8002, "desc": "Integration Service"},
    "12": {"name": "PLUGINS", "port": 8003, "desc": "Plugin Manager"},
    "13": {"name": "CACHE", "port": 6379, "desc": "Cache Service"},
    "14": {"name": "SOC", "port": 0, "desc": "Security Operations"},
    "15": {"name": "SECURITY", "port": 0, "desc": "Security Service"},
    "16": {"name": "UMS", "port": 0, "desc": "User Management"},
    "17": {"name": "AMS", "port": 0, "desc": "Asset Management"},
    "18": {"name": "AUD", "port": 0, "desc": "Audit Service"},
    "19": {"name": "LOG", "port": 0, "desc": "Logging Service"},
    "20": {"name": "DBADC", "port": 0, "desc": "Database Adapter"},
    "21": {"name": "SDAIS", "port": 11434, "desc": "AI Service"},
    "22": {"name": "ANALYTICS", "port": 8004, "desc": "Analytics Engine"},
    "23": {"name": "SEARCH", "port": 8005, "desc": "Search Service"},
    "24": {"name": "DMS", "port": 0, "desc": "Document Management"},
    "25": {"name": "FMS", "port": 0, "desc": "File Management"},
    "26": {"name": "KMS", "port": 0, "desc": "Knowledge Management"},
    "27": {"name": "RMS", "port": 0, "desc": "Record Management"},
    "28": {"name": "EXIM", "port": 0, "desc": "Export/Import Service"},
    "29": {"name": "WFS", "port": 0, "desc": "Workflow Service"},
    "30": {"name": "TASK", "port": 0, "desc": "Task Manager"},
    "31": {"name": "SCHEDULER", "port": 0, "desc": "Scheduler Service"},
    "32": {"name": "QUEUE", "port": 5672, "desc": "Queue Service"},
    "33": {"name": "MON", "port": 0, "desc": "Monitoring Service"},
    "34": {"name": "NOC", "port": 0, "desc": "Network Operations"},
    "35": {"name": "ROC", "port": 0, "desc": "Recovery Operations"},
    "36": {"name": "NTS", "port": 0, "desc": "Notification Service"},
    "37": {"name": "BRS", "port": 0, "desc": "Backup/Recovery"},
    "38": {"name": "ADMIN", "port": 0, "desc": "Admin Interface"},
    "39": {"name": "DEPLOY", "port": 0, "desc": "Deployment Service"},
    "40": {"name": "TRANSLATION", "port": 0, "desc": "Translation Service"},
    "41": {"name": "PAYMENT", "port": 0, "desc": "Payment Service"},
    "42": {"name": "TESTS", "port": 0, "desc": "Test Suite"},
    "43": {"name": "DOCS", "port": 0, "desc": "Documentation"},
    "44": {"name": "SCRIPTS", "port": 0, "desc": "Scripts"},
}

# ============================================================
# MÀU SẮC
# ============================================================

class C:
    RESET = "\033[0m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"

# ============================================================
# DATA CLASSES
# ============================================================

@dataclass
class SystemInfo:
    number: int
    code: str
    name: str
    description: str
    path: str
    exists: bool
    files: int = 0
    directories: int = 0
    python_files: int = 0
    javascript_files: int = 0
    typescript_files: int = 0
    json_files: int = 0
    yaml_files: int = 0
    config_files: int = 0
    models_found: List[str] = None
    status: str = "UNKNOWN"
    connectivity_state: str = "UNKNOWN"
    errors: List[str] = None
    
    def __post_init__(self):
        if self.models_found is None:
            self.models_found = []
        if self.errors is None:
            self.errors = []

@dataclass
class ServiceInfo:
    name: str
    status: str
    pid: Optional[int] = None
    port: Optional[int] = None
    details: Dict[str, Any] = None

@dataclass
class ConnectionInfo:
    source: str
    target: str
    type: str  # 'http', 'tcp', 'process'
    status: str
    details: Dict[str, Any] = None

# ============================================================
# LOGGER
# ============================================================

class Logger:
    def __init__(self, txt_path: Path):
        self.txt_path = txt_path
        self.console_output = []
        self.txt_path.write_text("", encoding="utf-8")
    
    def log(self, text: str, color: str = C.WHITE, to_file: bool = True):
        """Ghi log với màu sắc"""
        print(f"{color}{text}{C.RESET}")
        if to_file:
            with self.txt_path.open("a", encoding="utf-8") as f:
                f.write(text + "\n")
        self.console_output.append(text)
    
    def status(self, state: str, name: str, detail: str = ""):
        """Ghi log trạng thái"""
        colors = {
            "OK": C.GREEN,
            "FAIL": C.RED,
            "WARN": C.YELLOW,
            "INFO": C.CYAN,
            "SCAN": C.BLUE,
            "CONNECT": C.MAGENTA,
        }
        
        color = colors.get(state, C.WHITE)
        line = f"[{state:<6}] {name:<30} {detail}"
        self.log(line, color)
    
    def section(self, title: str):
        """Ghi log phần mới"""
        self.log("")
        self.log("=" * 80, C.CYAN)
        self.log(f" {title}", C.BOLD + C.CYAN)
        self.log("=" * 80, C.CYAN)
    
    def header(self):
        """Ghi header"""
        self.log("")
        self.log("=" * 80, C.GREEN)
        self.log("    SDA KEY - FULL 44 SYSTEM SCANNER v2.0", C.BOLD + C.GREEN)
        self.log("=" * 80, C.GREEN)
        self.log(f"ROOT      : {ROOT}")
        self.log(f"TIMESTAMP : {datetime.now()}")
        self.log(f"SYSTEM    : {platform.system()} {platform.release()}")
        self.log(f"PYTHON    : {sys.version}")
        self.log("=" * 80, C.GREEN)

# ============================================================
# SCANNER CLASS
# ============================================================

class SDAScanner:
    def __init__(self):
        self.logger = Logger(TXT_REPORT)
        self.results = {
            "system": {
                "name": "Smart Document Analytics",
                "root": str(ROOT),
                "timestamp": datetime.now().isoformat(),
                "python": sys.version,
                "platform": platform.system(),
                "platform_version": platform.release(),
            },
            "expected_systems": 44,
            "systems": [],
            "models": {},
            "ports": [],
            "services": [],
            "apis": [],
            "dependencies": [],
            "connections": [],
            "summary": {},
            "performance": {},
        }
        self.start_time = datetime.now()
    
    # ============================================================
    # 1. SCAN SYSTEMS
    # ============================================================
    
    def scan_systems(self):
        """Quét 44 hệ thống"""
        self.logger.section("1. FULL 44 SYSTEM SCAN")
        
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = {
                executor.submit(self._scan_single_system, number, data): number
                for number, data in SYSTEMS.items()
            }
            
            for future in as_completed(futures):
                system_info = future.result()
                self.results["systems"].append(system_info.__dict__)
                
                status_detail = (
                    f"files={system_info.files} "
                    f"py={system_info.python_files} "
                    f"js={system_info.javascript_files}"
                )
                
                if not system_info.exists:
                    self.logger.status("FAIL", system_info.code, "SYSTEM DIRECTORY MISSING")
                elif system_info.files == 0:
                    self.logger.status("WARN", system_info.code, "DIRECTORY EMPTY")
                else:
                    self.logger.status("OK", system_info.code, status_detail)
    
    def _scan_single_system(self, number: str, data: dict) -> SystemInfo:
        """Quét một hệ thống đơn lẻ"""
        code = f"{number}_{data['name']}"
        path = ROOT / code
        
        info = SystemInfo(
            number=int(number),
            code=code,
            name=data['name'],
            description=data['desc'],
            path=str(path),
            exists=path.exists(),
        )
        
        if not path.exists():
            info.status = "MISSING"
            return info
        
        try:
            all_files = [x for x in path.rglob("*") if x.is_file()]
            all_dirs = [x for x in path.rglob("*") if x.is_dir()]
            
            info.files = len(all_files)
            info.directories = len(all_dirs)
            info.python_files = sum(1 for f in all_files if f.suffix.lower() == ".py")
            info.javascript_files = sum(1 for f in all_files if f.suffix.lower() == ".js")
            info.typescript_files = sum(1 for f in all_files if f.suffix.lower() in {".ts", ".tsx"})
            info.json_files = sum(1 for f in all_files if f.suffix.lower() == ".json")
            info.yaml_files = sum(1 for f in all_files if f.suffix.lower() in {".yaml", ".yml"})
            
            # Tìm file config
            config_names = {".env", "config.py", "config.json", "config.yaml", "settings.py"}
            info.config_files = sum(1 for f in all_files if f.name.lower() in config_names)
            
            # Tìm model references
            model_patterns = ["model", "llm", "ai", "openai", "gemini", "claude", "ollama"]
            for f in all_files:
                if f.suffix.lower() in {".py", ".json", ".yaml", ".yml", ".md"}:
                    try:
                        content = f.read_text(encoding="utf-8", errors="ignore").lower()
                        for pattern in model_patterns:
                            if pattern in content:
                                info.models_found.append(pattern)
                    except:
                        pass
            
            info.models_found = list(set(info.models_found))
            info.status = "PRESENT" if info.files > 0 else "EMPTY"
            
        except Exception as e:
            info.status = "ERROR"
            info.errors.append(str(e))
        
        return info
    
    # ============================================================
    # 2. SCAN MODELS
    # ============================================================
    
    def scan_models(self):
        """Quét AI Models"""
        self.logger.section("2. AI / MODEL / LLM SCAN")
        
        model_patterns = [
            "openai", "gemini", "claude", "anthropic", "ollama",
            "llama", "mistral", "qwen", "huggingface", "transformers",
            "embedding", "sentence-transformer", "model", "llm",
            "rag", "retrieval", "agent", "vision", "vlm"
        ]
        
        found_models = {}
        extensions = {".py", ".json", ".yaml", ".yml", ".toml", ".env", ".txt", ".js", ".ts", ".md"}
        
        for file in ROOT.rglob("*"):
            if not file.is_file() or file.suffix.lower() not in extensions:
                continue
            
            try:
                content = file.read_text(encoding="utf-8", errors="ignore").lower()
            except:
                continue
            
            for pattern in model_patterns:
                if pattern in content:
                    if pattern not in found_models:
                        found_models[pattern] = []
                    found_models[pattern].append(str(file))
        
        self.results["models"] = found_models
        
        for model, files in found_models.items():
            self.logger.status("SCAN", model.upper(), f"references={len(files)}")
    
    # ============================================================
    # 3. SCAN ENVIRONMENT
    # ============================================================
    
    def scan_environment(self):
        """Quét biến môi trường AI"""
        self.logger.section("3. AI ENVIRONMENT")
        
        ai_patterns = ["OPENAI", "GEMINI", "CLAUDE", "ANTHROPIC", "OLLAMA", 
                      "LLM", "MODEL", "EMBEDDING", "HUGGINGFACE", "HF_", "AI_"]
        
        env_vars = {}
        for key, value in os.environ.items():
            upper_key = key.upper()
            if any(p in upper_key for p in ai_patterns):
                if any(x in upper_key for x in ["KEY", "TOKEN", "SECRET", "PASSWORD"]):
                    value = "***HIDDEN***"
                env_vars[key] = value
        
        if env_vars:
            for key, value in env_vars.items():
                self.logger.status("OK", key, str(value))
        else:
            self.logger.status("WARN", "AI ENVIRONMENT", "NO AI ENV VARIABLES")
    
    # ============================================================
    # 4. SCAN CONFIGS
    # ============================================================
    
    def scan_configs(self):
        """Quét file cấu hình"""
        self.logger.section("4. CONFIGURATION FILES")
        
        config_patterns = [
            ".env", "requirements.txt", "pyproject.toml", 
            "package.json", "docker-compose.yml", "config.py",
            "settings.py", ".gitignore", "README.md"
        ]
        
        for pattern in config_patterns:
            files = list(ROOT.rglob(pattern))
            if files:
                for file in files[:3]:  # Chỉ hiển thị tối đa 3 file
                    self.logger.status("OK", pattern, str(file))
                    self.results["dependencies"].append(str(file))
            else:
                self.logger.status("WARN", pattern, "NOT FOUND")
    
    # ============================================================
    # 5. SCAN APIS
    # ============================================================
    
    def scan_apis(self):
        """Quét API endpoints"""
        self.logger.section("5. API DISCOVERY")
        
        api_patterns = [
            r"FastAPI", r"Flask", r"APIRouter", r"Blueprint",
            r"@app\.(get|post|put|delete|patch)", r"router\.",
            r"/api/", r"@api_route", r"@router\.(get|post|put|delete)"
        ]
        
        api_files = []
        for file in ROOT.rglob("*"):
            if not file.is_file() or file.suffix.lower() not in {".py", ".js", ".ts"}:
                continue
            
            try:
                content = file.read_text(encoding="utf-8", errors="ignore")
            except:
                continue
            
            matches = []
            for pattern in api_patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    matches.append(pattern)
            
            if matches:
                api_files.append({"file": str(file), "patterns": matches})
                self.logger.status("SCAN", file.name, f"{len(matches)} endpoints")
        
        self.results["apis"] = api_files
    
    # ============================================================
    # 6. SCAN PYTHON SYNTAX
    # ============================================================
    
    def scan_python_syntax(self):
        """Kiểm tra syntax Python"""
        self.logger.section("6. PYTHON SYNTAX VALIDATION")
        
        python_files = list(ROOT.rglob("*.py"))
        passed = 0
        failed = 0
        
        for file in python_files:
            try:
                source = file.read_text(encoding="utf-8", errors="ignore")
                compile(source, str(file), "exec")
                passed += 1
            except Exception as e:
                failed += 1
                self.logger.status("FAIL", file.name, str(e).split("\n")[0])
        
        if failed == 0:
            self.logger.status("OK", "PYTHON SYNTAX", f"files={len(python_files)} PASSED")
        else:
            self.logger.status("FAIL", "PYTHON SYNTAX", f"passed={passed} failed={failed}")
    
    # ============================================================
    # 7. SCAN PORTS
    # ============================================================
    
    def scan_ports(self):
        """Quét cổng mạng"""
        self.logger.section("7. SERVICE PORTS")
        
        port_check = {
            3000: "Frontend",
            3001: "Web UI",
            5000: "Flask",
            8000: "FastAPI/Core",
            8080: "API Gateway",
            11434: "Ollama",
            5432: "PostgreSQL",
            6379: "Redis",
            5672: "RabbitMQ",
            9092: "Kafka",
        }
        
        for port, name in port_check.items():
            is_open = self._check_port(port)
            status = "OK" if is_open else "WARN"
            detail = "OPEN" if is_open else "CLOSED"
            self.logger.status(status, f"{name}:{port}", detail)
            
            self.results["ports"].append({
                "name": name,
                "port": port,
                "open": is_open
            })
    
    def _check_port(self, port: int, timeout: float = 0.5) -> bool:
        """Kiểm tra một cổng có đang mở không"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex(("127.0.0.1", port))
            sock.close()
            return result == 0
        except:
            return False
    
    # ============================================================
    # 8. SCAN OLLAMA
    # ============================================================
    
    def scan_ollama(self):
        """Quét Ollama service"""
        self.logger.section("8. OLLAMA AI SERVICE")
        
        # Kiểm tra process
        ollama_running = False
        for proc in psutil.process_iter(['name']):
            try:
                if 'ollama' in proc.info['name'].lower():
                    ollama_running = True
                    break
            except:
                pass
        
        if ollama_running:
            self.logger.status("OK", "OLLAMA", "PROCESS RUNNING")
            
            # Thử gọi API
            try:
                response = requests.get("http://localhost:11434/api/tags", timeout=2)
                if response.status_code == 200:
                    models = response.json().get("models", [])
                    self.logger.status("OK", "OLLAMA API", f"{len(models)} models available")
                    
                    for model in models[:5]:
                        self.logger.status("INFO", f"  Model", model.get("name", "unknown"))
            except:
                self.logger.status("WARN", "OLLAMA API", "API not responding")
        else:
            self.logger.status("WARN", "OLLAMA", "NOT RUNNING")
    
    # ============================================================
    # 9. SCAN PROCESSES
    # ============================================================
    
    def scan_processes(self):
        """Quét tiến trình đang chạy"""
        self.logger.section("9. RUNNING PROCESSES")
        
        targets = [
            "ollama", "python", "uvicorn", "node", "llama", 
            "vllm", "docker", "redis", "mysql", "postgres",
            "nginx", "rabbitmq", "kafka", "elasticsearch"
        ]
        
        found_processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                name = proc.info['name'].lower() if proc.info['name'] else ""
                if any(t in name for t in targets):
                    cmdline = " ".join(proc.info['cmdline'] or [])
                    found_processes.append({
                        "pid": proc.info['pid'],
                        "name": proc.info['name'],
                        "cmdline": cmdline[:100]
                    })
                    self.logger.status("OK", proc.info['name'], f"PID={proc.info['pid']}")
            except:
                pass
        
        self.results["services"] = found_processes
    
    # ============================================================
    # 10. SCAN DEPENDENCIES
    # ============================================================
    
    def scan_dependencies(self):
        """Quét dependencies Python"""
        self.logger.section("10. PYTHON DEPENDENCIES")
        
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "list", "--format=json"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                packages = json.loads(result.stdout)
                self.logger.status("OK", "PIP PACKAGES", f"{len(packages)} installed")
                
                # Kiểm tra các package AI quan trọng
                ai_packages = ["openai", "anthropic", "langchain", "transformers", 
                              "torch", "tensorflow", "ollama", "fastapi"]
                
                installed = [p["name"].lower() for p in packages]
                for pkg in ai_packages:
                    if pkg in installed:
                        version = next((p["version"] for p in packages if p["name"].lower() == pkg), None)
                        self.logger.status("OK", pkg, f"v{version}")
                    else:
                        self.logger.status("WARN", pkg, "NOT INSTALLED")
                
                self.results["dependencies"].extend(packages)
            else:
                self.logger.status("FAIL", "PIP", "Failed to list packages")
        except Exception as e:
            self.logger.status("WARN", "PIP", str(e))
    
    # ============================================================
    # 11. PERFORMANCE CHECK
    # ============================================================
    
    def check_performance(self):
        """Kiểm tra hiệu năng hệ thống"""
        self.logger.section("11. SYSTEM PERFORMANCE")
        
        try:
            # CPU
            cpu_percent = psutil.cpu_percent(interval=1)
            self.logger.status("INFO", "CPU", f"{cpu_percent}% used")
            
            # Memory
            memory = psutil.virtual_memory()
            self.logger.status("INFO", "Memory", f"{memory.percent}% used ({memory.used/1024**3:.1f}GB/{memory.total/1024**3:.1f}GB)")
            
            # Disk
            disk = psutil.disk_usage(str(ROOT))
            self.logger.status("INFO", "Disk", f"{disk.percent}% used ({disk.used/1024**3:.1f}GB/{disk.total/1024**3:.1f}GB)")
            
            self.results["performance"] = {
                "cpu": cpu_percent,
                "memory": memory.percent,
                "disk": disk.percent,
                "memory_total": memory.total,
                "disk_total": disk.total
            }
        except Exception as e:
            self.logger.status("WARN", "PERFORMANCE", str(e))
    
    # ============================================================
    # 12. ANALYZE CONNECTIONS
    # ============================================================
    
    def analyze_connections(self):
        """Phân tích kết nối giữa các hệ thống"""
        self.logger.section("12. CONNECTION ANALYSIS")
        
        connections = []
        
        # Phân tích từng system
        for system in self.results["systems"]:
            if not system["exists"]:
                state = "MISSING"
            elif system["files"] == 0:
                state = "EMPTY"
            elif system["python_files"] > 0 or system["javascript_files"] > 0:
                state = "IMPLEMENTED"
            else:
                state = "STRUCTURE_ONLY"
            
            system["connectivity_state"] = state
            
            if state == "IMPLEMENTED":
                self.logger.status("INFO", system["code"], state)
            elif state == "STRUCTURE_ONLY":
                self.logger.status("WARN", system["code"], state)
    
    # ============================================================
    # 13. SUMMARY
    # ============================================================
    
    def generate_summary(self):
        """Tạo báo cáo tổng kết"""
        self.logger.section("13. FINAL SUMMARY")
        
        total = len(self.results["systems"])
        exists = sum(1 for x in self.results["systems"] if x["exists"])
        missing = sum(1 for x in self.results["systems"] if not x["exists"])
        implemented = sum(1 for x in self.results["systems"] if x.get("connectivity_state") == "IMPLEMENTED")
        open_ports = sum(1 for x in self.results["ports"] if x["open"])
        
        self.results["summary"] = {
            "expected": 44,
            "scanned": total,
            "exists": exists,
            "missing": missing,
            "implemented": implemented,
            "model_references": len(self.results.get("models", {})),
            "api_files": len(self.results.get("apis", [])),
            "open_ports": open_ports,
            "services_running": len(self.results.get("services", [])),
        }
        
        # Hiển thị summary
        self.logger.log("")
        self.logger.log(f"📊 EXPECTED SYSTEMS : 44", C.BOLD + C.CYAN)
        self.logger.log(f"📁 SCANNED          : {total}", C.BOLD)
        self.logger.log(f"✅ EXISTS           : {exists}", C.GREEN)
        self.logger.log(f"❌ MISSING          : {missing}", C.RED if missing > 0 else C.GREEN)
        self.logger.log(f"⚡ IMPLEMENTED      : {implemented}", C.GREEN)
        self.logger.log(f"🤖 MODEL REFERENCES : {len(self.results.get('models', {}))}", C.MAGENTA)
        self.logger.log(f"🔌 OPEN PORTS       : {open_ports}", C.CYAN)
        self.logger.log(f"🔄 SERVICES RUNNING : {len(self.results.get('services', []))}", C.CYAN)
    
    # ============================================================
    # 14. SAVE REPORTS
    # ============================================================
    
    def save_reports(self):
        """Lưu báo cáo"""
        # JSON Report
        with JSON_REPORT.open("w", encoding="utf-8") as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False, default=str)
        
        # HTML Report
        self._generate_html_report()
        
        self.logger.status("OK", "JSON REPORT", str(JSON_REPORT))
        self.logger.status("OK", "HTML REPORT", str(HTML_REPORT))
        self.logger.status("OK", "TEXT REPORT", str(TXT_REPORT))
    
    def _generate_html_report(self):
        """Tạo báo cáo HTML"""
        html_template = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>SDA Full System Scan Report</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
                .container { max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }
                h2 { color: #34495e; margin-top: 30px; }
                .status-ok { color: #27ae60; }
                .status-fail { color: #e74c3c; }
                .status-warn { color: #f39c12; }
                .status-info { color: #3498db; }
                table { width: 100%; border-collapse: collapse; margin: 15px 0; }
                th, td { padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }
                th { background: #34495e; color: white; }
                tr:hover { background: #f9f9f9; }
                .summary-box { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin: 20px 0; }
                .summary-item { background: #f8f9fa; padding: 15px; border-radius: 5px; text-align: center; }
                .summary-number { font-size: 32px; font-weight: bold; color: #2c3e50; }
                .summary-label { color: #7f8c8d; margin-top: 5px; }
                .timestamp { color: #95a5a6; font-size: 14px; margin-top: 20px; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📊 SDA Full 44 System Scan Report</h1>
                <p class="timestamp">Generated: {timestamp}</p>
                <p><strong>System:</strong> {platform} - {platform_version}</p>
                <p><strong>Python:</strong> {python}</p>
                <p><strong>Root:</strong> {root}</p>
                
                <h2>📈 Summary</h2>
                <div class="summary-box">
                    <div class="summary-item">
                        <div class="summary-number">{expected}</div>
                        <div class="summary-label">Expected Systems</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-number">{exists}</div>
                        <div class="summary-label">✅ Systems Found</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-number">{missing}</div>
                        <div class="summary-label">❌ Missing</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-number">{implemented}</div>
                        <div class="summary-label">⚡ Implemented</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-number">{open_ports}</div>
                        <div class="summary-label">🔌 Open Ports</div>
                    </div>
                    <div class="summary-item">
                        <div class="summary-number">{services}</div>
                        <div class="summary-label">🔄 Running Services</div>
                    </div>
                </div>
                
                <h2>📁 System Status</h2>
                <table>
                    <tr>
                        <th>#</th>
                        <th>System</th>
                        <th>Status</th>
                        <th>Files</th>
                        <th>Python</th>
                        <th>JS/TS</th>
                        <th>Connectivity</th>
                    </tr>
                    {systems_table}
                </table>
                
                <h2>🤖 AI Models Found</h2>
                <ul>
                    {models_list}
                </ul>
                
                <h2>🔌 Open Ports</h2>
                <ul>
                    {ports_list}
                </ul>
                
                <h2>🔄 Running Services</h2>
                <ul>
                    {services_list}
                </ul>
                
                <p class="timestamp">Report generated by SDA Key Scanner v2.0</p>
            </div>
        </body>
        </html>
        """
        
        summary = self.results["summary"]
        
        # Systems table
        systems_rows = ""
        for s in self.results["systems"]:
            status_color = "status-ok" if s["exists"] else "status-fail"
            status_text = "✅" if s["exists"] else "❌"
            systems_rows += f"""
                <tr>
                    <td>{s['number']}</td>
                    <td><strong>{s['code']}</strong><br><small>{s.get('description', '')}</small></td>
                    <td class="{status_color}">{status_text} {s['status']}</td>
                    <td>{s['files']}</td>
                    <td>{s.get('python_files', 0)}</td>
                    <td>{s.get('javascript_files', 0)} + {s.get('typescript_files', 0)}</td>
                    <td>{s.get('connectivity_state', 'UNKNOWN')}</td>
                </tr>
            """
        
        # Models list
        models_list = ""
        for model, files in self.results.get("models", {}).items():
            models_list += f"<li><strong>{model}</strong> ({len(files)} references)</li>"
        
        # Ports list
        ports_list = ""
        for p in self.results["ports"]:
            status_icon = "✅" if p["open"] else "❌"
            ports_list += f"<li>{status_icon} {p['name']}:{p['port']} - {'Open' if p['open'] else 'Closed'}</li>"
        
        # Services list
        services_list = ""
        for s in self.results["services"][:20]:
            services_list += f"<li>PID {s['pid']}: {s['name']}</li>"
        
        html = html_template.format(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            platform=self.results["system"]["platform"],
            platform_version=self.results["system"]["platform_version"],
            python=self.results["system"]["python"],
            root=self.results["system"]["root"],
            expected=summary["expected"],
            exists=summary["exists"],
            missing=summary["missing"],
            implemented=summary["implemented"],
            open_ports=summary["open_ports"],
            services=summary["services_running"],
            systems_table=systems_rows,
            models_list=models_list or "<li>No models found</li>",
            ports_list=ports_list or "<li>No ports scanned</li>",
            services_list=services_list or "<li>No services running</li>"
        )
        
        HTML_REPORT.write_text(html, encoding="utf-8")
    
    # ============================================================
    # 15. MAIN EXECUTION
    # ============================================================
    
    def run(self):
        """Chạy toàn bộ quá trình scan"""
        self.logger.header()
        
        # Kiểm tra root
        if not ROOT.exists():
            self.logger.status("FAIL", "SDA ROOT", "ROOT NOT FOUND")
            sys.exit(1)
        self.logger.status("OK", "SDA ROOT", str(ROOT))
        
        # Chạy các scan
        self.scan_systems()
        self.scan_models()
        self.scan_environment()
        self.scan_configs()
        self.scan_apis()
        self.scan_python_syntax()
        self.scan_ports()
        self.scan_ollama()
        self.scan_processes()
        self.scan_dependencies()
        self.check_performance()
        self.analyze_connections()
        self.generate_summary()
        self.save_reports()
        
        # Hoàn thành
        self.logger.log("")
        self.logger.log("=" * 80, C.GREEN)
        self.logger.log("✅ SDA FULL 44 SYSTEM TEST COMPLETED", C.BOLD + C.GREEN)
        self.logger.log("=" * 80, C.GREEN)
        
        elapsed = datetime.now() - self.start_time
        self.logger.log(f"⏱️  Elapsed time: {elapsed.total_seconds():.2f} seconds", C.CYAN)


# ============================================================
# MAIN
# ============================================================

def main():
    try:
        scanner = SDAScanner()
        scanner.run()
    except KeyboardInterrupt:
        print("\n\n⚠️  Scan interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()