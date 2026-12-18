from subprocess import run
from os import name

MIN_LENGTH = 8 # Definir o tamanho minimo de senha

UNITS = [
    ("anos", 60 * 60 * 24 * 365.25),
    ("dias", 60 * 60 * 24),
    ("horas", 60 * 60),
    ("minutos", 60),
    ("segundos", 1),
]

LEVEL_STYLES = {
    "very_weak": ("red", "MUITO FRACA"),
    "weak": ("bright_red", "FRACA"),
    "medium": ("yellow", "MÉDIA"),
    "strong": ("green", "FORTE"),
    "very_strong": ("bright_green", "MUITO FORTE"),
}

SCENARIO_LABELS = {
    "online_throttled": "Online (throttled)",
    "offline_slow_hash": "Offline (slow hash)",
    "offline_fast_hash": "Offline (fast hash)",
}

EXIT_WORDS = ["sair", "não", "exit", "n", "no", "quit", "q"]

def make_result(
        score: int = 0, level: str = None, 
        is_strong: bool = False, 
        reasons: list = None, 
        brute_force: dict = None
    ) -> dict:
    
    return {
        "score": score,
        "level": level,
        "is_strong": is_strong,
        "reasons": reasons if reasons is not None else [],
        "brute_force": brute_force if brute_force is not None else {},
    }

def clear():
    run("cls" if name == "nt" else "clear", shell=True)