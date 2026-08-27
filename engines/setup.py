# ============================================================
# CONFIGURACIÓN INICIAL — Instala herramientas y crea configs
# ============================================================
import subprocess
import os
import yaml

def ejecutar_setup():
    herramientas = ["safety", "bandit"]
    for h in herramientas:
        try:
            subprocess.run([h, "--version"], check=True, capture_output=True)
            print(f"{h} ya instalado.")
        except:
            print(f"Instalando {h}...")
            subprocess.run(["pip", "install", h], check=True)
    # Crear config bandit
    bandit_config = {"profiles": {"default": {"checks": ["*"], "exclude": ["tests", "venv", "__pycache__"]}}}
    os.makedirs("config", exist_ok=True)
    with open("config/bandit.yaml", "w") as f:
        yaml.dump(bandit_config, f)
    print("✅ Configuración inicial completada.")

if __name__ == "__main__":
    ejecutar_setup()
