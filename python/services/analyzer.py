from utils.config import MIN_LENGTH, UNITS, make_result
import re
import math

class PasswordAnalyzer:
    def has_min_length(self, pwd) -> bool:
        return len(pwd) >= MIN_LENGTH

    def has_digit(self, pwd) -> bool:
        return any(char.isdigit() for char in pwd)

    def has_uppercase(self, pwd) -> bool:
        return any(char.isupper() for char in pwd)

    def has_lowercase(self, pwd) -> bool:
        return any(char.islower() for char in pwd)

    def has_special_char(self, pwd) -> bool:
        return bool(re.search(r"[^a-zA-Z0-9]", pwd))

    def estimate_charset_size(self, pwd: str) -> int:
        charset = 0

        if self.has_lowercase(pwd): charset += 26
        if self.has_uppercase(pwd): charset += 26
        if self.has_digit(pwd): charset += 10
        if self.has_special_char(pwd): charset += 32 # ascii restante
        return charset

    def estimate_brute_force(self, pwd: str) -> dict:
        if not pwd:
            return {
                "charset_size": 0,
                "entropy_bits": 0.0,
                "scenarios": {},
            }

        charset = self.estimate_charset_size(pwd)
        length = len(pwd)

        # Entropia teórica simples: L * log2(N)
        entropy_bits = length * math.log2(charset)

        # Média de tentativas = N^L / 2  =>  log10(avg) = L * log10(N) - log10(2)
        log10_avg_guesses = length * math.log10(charset) - math.log10(2)

        # Pesquisas reais feitas com CVES e IA
        scenarios = {
            "online_throttled": 100,          # ~100 req/s (API/login com rate limit)
            "offline_slow_hash": 10_000,       # ~10k H/s (bcrypt/Argon2 bem ajustado)
            "offline_fast_hash": 10_000_000_000,  # ~10B H/s (MD5/SHA1 em GPU)
        }

        result = {}
        for name, rate in scenarios.items():
            log10_seconds = log10_avg_guesses - math.log10(rate)
            result[name] = {
                "guesses_per_second": rate,
                "log10_seconds": round(log10_seconds, 2),
                "human": self._format_log_seconds(log10_seconds),
            }

        return {
            "charset_size": charset,
            "entropy_bits": round(entropy_bits, 1),
            "scenarios": result,
        }

    def _format_log_seconds(self, log10_sec: float) -> str:
        if log10_sec < 0: return "menos de 1 segundo"
        
        # > ~30 bilhões de anos
        if log10_sec > 18: return "Eras geológicas - inviavel"

        seconds = 10 ** log10_sec

        for label, unit_sec in UNITS:
            if seconds >= unit_sec:
                value = seconds / unit_sec
                return f"{value:.1f} {label}"
        return "instantâneo"

    def make_score(self, pwd: str) -> dict:
        if not pwd:
            return make_result(
                0, "very_weak", 
                False, ["A senha não pode estar vazia."], {}
            )

        score = 0
        reasons = []

        # Avaliação dos critérios
        has_len = self.has_min_length(pwd)
        has_upper = self.has_uppercase(pwd)
        has_lower = self.has_lowercase(pwd)
        has_digit = self.has_digit(pwd)
        has_special = self.has_special_char(pwd)

        # Pontuação de tamanho
        length = len(pwd)
        if has_len:
            score += 25
            if length >= 12: score += 15
            if length >= 16: score += 10
        else: reasons.append("Use pelo menos 8 caracteres.")

        # Pontuação de variedade
        CHECKS = [
            (has_upper, 12, "Adicione ao menos uma letra maiúscula."),
            (has_lower, 12, "Adicione ao menos uma letra minúscula."),
            (has_digit, 13, "Adicione ao menos um número."),
            (has_special, 13, "Adicione ao menos um caractere especial."),
        ]

        for passed, points, msg in CHECKS:
            if passed: score += points
            else: reasons.append(msg)

        # Penalidades simples - Repetição de caracteres iguais seguidos (ex: aaa, 111)
        if re.search(r"(.)\1{2,}", pwd):
            score -= 15
            reasons.append("Evite repetir o mesmo caractere 3 ou mais vezes seguidas.")

        # Teto de segurança para senhas menores que 8 caracteres
        if not has_len: score = min(score, 39)

        # Clamp final (0 a 100)
        score = max(0, min(100, score))

        # Classificação de senha
        if score < 30: level = "very_weak"
        elif score < 50: level = "weak"
        elif score < 70: level = "medium"
        elif score < 85: level = "strong"
        else: level = "very_strong"

        is_strong = score >= 70 and has_len
        brute_force_info = self.estimate_brute_force(pwd)

        return make_result(
            score, level, is_strong, 
            reasons, brute_force_info
        )
