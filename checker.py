import math
import re

COMMON_PASSWORDS = {
    "123456", "123456789", "password", "qwerty", "azerty", "azerty123",
    "qwerty123", "admin", "letmein", "welcome", "iloveyou", "abc123",
    "password1", "motdepasse", "000000", "111111",
}

KEYBOARD_ROWS = [
    "azertyuiop", "qsdfghjklm", "wxcvbn",
    "qwertyuiop", "asdfghjkl", "zxcvbnm", "0123456789",
]


def calculate_entropy(password: str) -> float:
    if not password:
        return 0.0
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(not c.isalnum() for c in password):
        pool += 32
    return round(len(password) * math.log2(pool), 2) if pool else 0.0


def detect_patterns(password: str) -> list[str]:
    findings: list[str] = []
    lower = password.lower()
    if lower in COMMON_PASSWORDS:
        findings.append("Mot de passe courant détecté")
    if re.search(r"(.)\1{2,}", lower):
        findings.append("Répétition de caractères (ex. aaa, 111)")
    for row in KEYBOARD_ROWS:
        rev_row = row[::-1]
        for i in range(len(row) - 2):
            seq, rev_seq = row[i : i + 3], rev_row[i : i + 3]
            if seq in lower or rev_seq in lower:
                findings.append(f"Suite clavier détectée ({seq})")
                break
    return findings


def progress_bar(score: int, width: int = 20) -> str:
    clamped = max(0, min(100, score))
    filled = round((clamped / 100) * width)
    return f"[{'#' * filled}{'.' * (width - filled)}] {clamped}%"


def evaluate_password(password: str) -> dict:
    entropy = calculate_entropy(password)
    patterns = detect_patterns(password)
    score = 0
    length = len(password)
    if length >= 8:
        score += 20
    if length >= 12:
        score += 15
    if length >= 16:
        score += 10
    if any(c.islower() for c in password):
        score += 10
    if any(c.isupper() for c in password):
        score += 15
    if any(c.isdigit() for c in password):
        score += 15
    if any(not c.isalnum() for c in password):
        score += 15
    for finding in patterns:
        if "courant" in finding:
            score -= 40
        elif "clavier" in finding or "Répétition" in finding:
            score -= 15
    score = max(0, min(100, score))
    if score < 35:
        level = "Faible"
    elif score < 65:
        level = "Moyen"
    elif score < 85:
        level = "Fort"
    else:
        level = "Très fort"
    return {"score": score, "level": level, "entropy": entropy, "patterns": patterns}


def print_report(password: str) -> None:
    result = evaluate_password(password)
    print("\n--- Rapport de robustesse ---")
    print(f"Force     : {result['level']} {progress_bar(result['score'])}")
    print(f"Entropie  : {result['entropy']} bits")
    if result["patterns"]:
        print("Alertes   : " + ", ".join(result["patterns"]))
    else:
        print("Alertes   : Aucun pattern faible détecté")
