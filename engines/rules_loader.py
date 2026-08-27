# ============================================================
# CARGADOR DE REGLAS — Desde YAML
# ============================================================
import yaml
import os
import re

class RulesLoader:
    def __init__(self, config_path="config/rules.yaml"):
        self.path = config_path
        self.rules = self.cargar()

    def cargar(self):
        if not os.path.exists(self.path):
            default = {
                "patrones": {
                    "sql_injection": r"(\b(select|union|insert|drop|delete|update)\b.*\b(from|into)\b)|(--)|(;.*--)",
                    "xss": r"(<script|javascript:|onerror=|onload=|alert\()",
                    "path_traversal": r"(\.\./|\.\.\\)",
                    "command_injection": r"(\|.*\||;.*;|&\s*&)"
                },
                "personalizados": {
                    "mi_regla": r"mi_patron"
                }
            }
            os.makedirs("config", exist_ok=True)
            with open(self.path, "w") as f:
                yaml.dump(default, f)
            return default
        with open(self.path, "r") as f:
            return yaml.safe_load(f)

    def obtener_patrones(self):
        todos = {}
        for nombre, patron in self.rules.get("patrones", {}).items():
            todos[nombre] = re.compile(patron, re.IGNORECASE)
        for nombre, patron in self.rules.get("personalizados", {}).items():
            todos[nombre] = re.compile(patron, re.IGNORECASE)
        return todos
