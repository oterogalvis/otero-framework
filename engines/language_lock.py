# ============================================================
# MOTOR DE BLOQUEO DE IDIOMA
# ============================================================
import re
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0

class LanguageLockEngine:
    def __init__(self):
        self.locked_language = None
        self.allowed = ["en", "es", "zh", "fr", "de", "it", "pt", "ja", "ko", "ar", "ru"]
        self.fallback = "es"
        self.last_detected = None
        self.audit = []

    def detect_language(self, text):
        if len(text.strip()) < 3:
            return self.last_detected or self.fallback
        try:
            lang = detect(text)
            if lang.startswith("zh"):
                return "zh"
            return lang if lang in self.allowed else self.fallback
        except:
            return self.fallback

    def process_input(self, text):
        if text.strip().startswith("!lang "):
            override = text.strip().split(" ")[1].lower()
            if override in ["es", "en", "zh", "fr", "de", "it", "pt", "ja", "ko", "ar", "ru"]:
                self.locked_language = override
                self.audit.append(f"Sobrescritura a {override}")
                return {"action": "override", "response_language": override}
        if self.locked_language:
            return {"action": "locked", "response_language": self.locked_language}
        detected = self.detect_language(text)
        self.last_detected = detected
        return {"action": "detected", "response_language": detected}

    def reset(self):
        self.locked_language = None
        self.audit.append("Reinicio de bloqueo")

    def set_lock(self, lang):
        if lang in self.allowed:
            self.locked_language = lang
            self.audit.append(f"Bloqueo manual a {lang}")
