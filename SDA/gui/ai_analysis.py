# ============================================================
# ai_analysis.py - BỘ PHÂN TÍCH AI AN TOÀN CHO GUI SDA
# Wrapper an toàn (graceful degradation) cho các module SDAIS
# Không bao giờ làm crash GUI khi AI gặp lỗi
# ============================================================
"""
AI Analysis - Analytics an toàn cho GUI SDA.

Wrap các module AI từ 21_SDAIS (NLP, sentiment, entities, keywords,
summarization, trend, anomaly, forecasting) với try/except toàn bộ.
Nếu module AI không có sẵn -> trả về kết quả dự phòng (fallback)
bằng các thuật toán nội bộ đơn giản, đảm bảo GUI luôn hoạt động.
"""

from __future__ import annotations

import os
import sys
import json
import re
import math
import statistics
from datetime import datetime
from typing import Dict, Any, List, Optional

# ===== Đường dẫn SDAIS =====
_SDAIS_DIR = os.path.join(os.path.dirname(__file__), "..", "21_SDAIS")
_SDAIS_DIR = os.path.abspath(_SDAIS_DIR)


class AIAnalysis:
    """Bộ phân tích AI an toàn cho GUI SDA."""

    def __init__(self):
        self._ai_initialized = False
        self._modules = {}
        self._fallback_mode = False
        self._load_ai_modules()

    # ------------------------------------------------------------------
    # Nạp module AI (không bao giờ crash)
    # ------------------------------------------------------------------
    def _load_ai_modules(self):
        """Nạp các module SDAIS nếu có, ngược lại dùng fallback."""
        try:
            if _SDAIS_DIR not in sys.path:
                sys.path.insert(0, _SDAIS_DIR)

            from nlp_engine import NPLEngine
            from sentiment_analyzer import SentimentAnalyzer
            from entity_extractor import EntityExtractor
            from summarization import Summarization
            from trend_analyzer import TrendAnalyzer
            from anomaly_detector import AnomalyDetector

            nlp = NPLEngine()
            nlp.initialize()
            senti = SentimentAnalyzer()
            senti.initialize()
            ent = EntityExtractor()
            ent.initialize()
            summ = Summarization()
            summ.initialize()
            trend = TrendAnalyzer()
            trend.initialize()
            anomaly = AnomalyDetector()
            anomaly.initialize()

            self._modules = {
                "nlp": nlp,
                "sentiment": senti,
                "entities": ent,
                "summary": summ,
                "trend": trend,
                "anomaly": anomaly,
            }
            self._ai_initialized = True
            self._fallback_mode = False
        except Exception as e:  # noqa: BLE001
            # Không có AI -> chuyển sang fallback, KHÔNG crash
            self._ai_initialized = False
            self._fallback_mode = True
            self._ai_error = str(e)

    @property
    def is_ai_available(self) -> bool:
        return self._ai_initialized

    @property
    def is_fallback(self) -> bool:
        return self._fallback_mode

    def get_status(self) -> Dict[str, Any]:
        """Trạng thái AI engine."""
        return {
            "ai_available": self._ai_initialized,
            "fallback_mode": self._fallback_mode,
            "error": getattr(self, "_ai_error", None),
            "timestamp": datetime.now().isoformat(),
            "modules": list(self._modules.keys()),
        }

    # ------------------------------------------------------------------
    # PHÂN TÍCH VĂN BẢN
    # ------------------------------------------------------------------
    def analyze_text(self, text: str) -> Dict[str, Any]:
        """Phân tích văn bản tổng hợp: thống kê + sentiment + entities + keywords."""
        if not text or not text.strip():
            return {"error": "Vui lòng nhập nội dung để phân tích", "success": False}

        result = {
            "success": True,
            "text": text[:200] + "..." if len(text) > 200 else text,
            "length": len(text),
            "stats": self._text_stats(text),
            "sentiment": self._analyze_sentiment(text),
            "entities": self._extract_entities(text),
            "keywords": self._extract_keywords(text),
            "summary": self._summarize(text),
            "ai_used": self._ai_initialized,
        }
        return result

    def _text_stats(self, text: str) -> Dict[str, Any]:
        if self._modules.get("nlp"):
            try:
                return self._modules["nlp"].analyze(text, "general")
            except Exception:  # noqa: BLE001
                pass
        words = text.split()
        sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
        return {
            "word_count": len(words),
            "sentence_count": len(sentences),
            "char_count": len(text),
            "unique_words": len(set(w.lower() for w in words)),
            "avg_word_length": round(sum(len(w) for w in words) / len(words), 2) if words else 0,
        }

    def _analyze_sentiment(self, text: str) -> Dict[str, Any]:
        if self._modules.get("sentiment"):
            try:
                return self._modules["sentiment"].analyze(text)
            except Exception:  # noqa: BLE001
                pass
        # Fallback
        pos = ["tốt", "hay", "đẹp", "tuyệt", "vui", "thành công", "hiệu quả", "chất lượng"]
        neg = ["xấu", "tệ", "buồn", "khó", "lỗi", "kém", "thất bại", "chán"]
        words = text.lower().split()
        pc = sum(1 for w in words if w in pos)
        nc = sum(1 for w in words if w in neg)
        if pc > nc:
            return {"sentiment": "positive", "score": pc / (pc + nc + 1), "positive_words": pc, "negative_words": nc}
        if nc > pc:
            return {"sentiment": "negative", "score": -nc / (pc + nc + 1), "positive_words": pc, "negative_words": nc}
        return {"sentiment": "neutral", "score": 0, "positive_words": pc, "negative_words": nc}

    def _extract_entities(self, text: str) -> Dict[str, Any]:
        if self._modules.get("entities"):
            try:
                return self._modules["entities"].extract(text)
            except Exception:  # noqa: BLE001
                pass
        pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b|\b(0[0-9]{9,11})\b|\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b|https?://[^\s]+"
        matches = re.findall(pattern, text)
        return {"entities": [{"type": "detected", "value": m} for m in matches], "total": len(matches)}

    def _extract_keywords(self, text: str) -> Dict[str, Any]:
        if self._modules.get("nlp"):
            try:
                return self._modules["nlp"].analyze(text, "keywords")
            except Exception:  # noqa: BLE001
                pass
        stopwords = {"và", "của", "để", "là", "trong", "các", "những", "một", "tại", "có", "cho", "với"}
        words = [w.lower() for w in re.findall(r"\w+", text) if w.lower() not in stopwords and len(w) > 2]
        freq = {}
        for w in words:
            freq[w] = freq.get(w, 0) + 1
        top = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]
        return {"keywords": top, "total_keywords": len(words), "unique_keywords": len(freq)}

    def _summarize(self, text: str) -> Dict[str, Any]:
        if self._modules.get("summary"):
            try:
                return self._modules["summary"].summarize(text)
            except Exception:  # noqa: BLE001
                pass
        sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
        if len(sentences) <= 3:
            summary = text
        else:
            summary = ". ".join(sentences[:3]) + "."
        return {"summary": summary, "original_length": len(text), "summary_length": len(summary)}

    # ------------------------------------------------------------------
    # PHÂN TÍCH SỐ LIỆU
    # ------------------------------------------------------------------
    def analyze_numbers(self, numbers: List[float], labels: Optional[List[str]] = None) -> Dict[str, Any]:
        """Phân tích chuỗi số: thống kê + trend + forecast + anomaly."""
        if not numbers:
            return {"error": "Không có dữ liệu số", "success": False}

        cleaned = []
        for n in numbers:
            try:
                cleaned.append(float(n))
            except (TypeError, ValueError):
                continue
        if not cleaned:
            return {"error": "Dữ liệu không hợp lệ", "success": False}

        stats = {
            "count": len(cleaned),
            "min": min(cleaned),
            "max": max(cleaned),
            "avg": statistics.mean(cleaned),
            "median": statistics.median(cleaned),
            "stdev": statistics.stdev(cleaned) if len(cleaned) > 1 else 0,
            "sum": sum(cleaned),
        }

        analysis = {
            "success": True,
            "stats": stats,
            "trend": self._trend(cleaned),
            "forecast": self._forecast(cleaned),
            "anomaly": self._anomaly(cleaned),
            "data": cleaned,
            "labels": labels,
            "ai_used": self._ai_initialized,
        }
        return analysis

    def _trend(self, values: List[float]) -> Dict[str, Any]:
        if self._modules.get("trend"):
            try:
                data = [{"value": v, "timestamp": str(i)} for i, v in enumerate(values)]
                return self._modules["trend"].analyze(data)
            except Exception:  # noqa: BLE001
                pass
        if len(values) < 2:
            return {"direction": "stable", "change": 0}
        first, last = values[0], values[-1]
        change = ((last - first) / first * 100) if first != 0 else 0
        direction = "up" if change > 5 else ("down" if change < -5 else "stable")
        return {"direction": direction, "change": round(change, 2), "first_value": first, "last_value": last}

    def _forecast(self, values: List[float], steps: int = 3) -> List[float]:
        if self._modules.get("trend"):
            try:
                data = [{"value": v, "timestamp": str(i)} for i, v in enumerate(values)]
                res = self._modules["trend"].analyze(data)
                return res.get("forecast", [])
            except Exception:  # noqa: BLE001
                pass
        if len(values) < 2:
            return []
        window = min(3, len(values))
        avg = sum(values[-window:]) / window
        return [round(avg + (i + 1) * 0.5, 2) for i in range(steps)]

    def _anomaly(self, values: List[float]) -> Dict[str, Any]:
        if self._modules.get("anomaly"):
            try:
                return self._modules["anomaly"].detect(values)
            except Exception:  # noqa: BLE001
                pass
        if len(values) < 3:
            return {"anomalies": [], "count": 0}
        mean = statistics.mean(values)
        std = statistics.stdev(values)
        anomalies = []
        for i, v in enumerate(values):
            if std > 0 and abs(v - mean) > 2 * std:
                anomalies.append({"index": i, "value": v, "deviation": abs(v - mean) / std})
        return {"anomalies": anomalies, "count": len(anomalies), "total_points": len(values)}

    # ------------------------------------------------------------------
    # PHÂN TÍCH SỨC KHỎE HỆ THỐNG (43 systems)
    # ------------------------------------------------------------------
    def analyze_system_health(self, stats: Dict[str, Any]) -> Dict[str, Any]:
        """Tạo insight thông minh về sức khỏe 43 hệ thống."""
        total = stats.get("total", 0)
        present = stats.get("present", 0)
        empty = stats.get("empty", 0)
        missing = stats.get("missing", 0)
        online = stats.get("online", 0)

        health_score = 0
        if total > 0:
            health_score = round((present * 1.0 + online * 0.5) / total * 100, 1)

        insights = []
        if online > 0:
            insights.append(f"🟢 {online} hệ thống đang online — hệ thống mạng hoạt động tốt.")
        if missing > 0:
            insights.append(f"❌ {missing} hệ thống thiếu thư mục — cần kiểm tra cài đặt.")
        if empty > 0:
            insights.append(f"⚠️ {empty} hệ thống thư mục trống — cần khởi tạo dữ liệu.")
        if health_score >= 80:
            insights.append(f"🏆 Sức khỏe hệ thống tốt ({health_score}%) — giữ vững trạng thái này.")
        elif health_score >= 50:
            insights.append(f"⚙️ Sức khỏe hệ thống trung bình ({health_score}%) — nên kiểm tra hệ thống thiếu/trống.")
        else:
            insights.append(f"🚨 Sức khỏe hệ thống thấp ({health_score}%) — cần can thiệp ngay.")

        if not insights:
            insights.append("ℹ️ Chưa có dữ liệu để phân tích.")

        return {
            "success": True,
            "health_score": health_score,
            "insights": insights,
            "stats": stats,
            "ai_used": True,
        }

    # ------------------------------------------------------------------
    # PHÂN TÍCH CHI TIẾT MỘT HỆ THỐNG
    # ------------------------------------------------------------------
    def analyze_single_system(self, system: Dict[str, Any]) -> Dict[str, Any]:
        """Phân tích chi tiết một hệ thống để hiển thị rõ ràng."""
        status = system.get("status", "missing")
        online = system.get("online", False)
        status_map = {
            "present": ("Sẵn sàng", "✅", "#64ffda"),
            "empty": ("Thư mục trống", "⚠️", "#fdcb6e"),
            "missing": ("Thiếu thư mục", "❌", "#ff6b6b"),
        }
        st_text, st_icon, st_color = status_map.get(status, ("Không rõ", "❓", "#8892b0"))
        conn = "🟢 Online" if online else "⚪ Offline"

        recommendations = []
        if status == "missing":
            recommendations.append("Cài đặt thư mục hệ thống bị thiếu.")
        if status == "empty":
            recommendations.append("Khởi tạo dữ liệu/scripts cho hệ thống.")
        if not online and system.get("port"):
            recommendations.append(f"Khởi động service ở cổng {system['port']}.")
        if not recommendations:
            recommendations.append("Hệ thống hoạt động bình thường, không cần can thiệp.")

        return {
            "code": system.get("code"),
            "name": system.get("name"),
            "status_text": st_text,
            "status_icon": st_icon,
            "status_color": st_color,
            "connection": conn,
            "port": system.get("port") or "N/A",
            "group": system.get("group"),
            "path": system.get("path"),
            "desc": system.get("desc"),
            "recommendations": recommendations,
        }


# Singleton
_analysis = None


def get_ai_analysis() -> AIAnalysis:
    """Lấy singleton AIAnalysis."""
    global _analysis
    if _analysis is None:
        _analysis = AIAnalysis()
    return _analysis
