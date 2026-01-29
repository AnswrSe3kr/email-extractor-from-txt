"""
🧪 Validação de e-mails (regex avançado) e domínios (estrutural).

Estratégia de validação de e-mail:
- Regex (re): filtro rápido de sintaxe; fallback quando email-validator não está instalado.
- email-validator: valida sintaxe + normaliza e-mail (RFC).
  Requer instalação: https://pypi.org/project/email-validator/
  Usado com check_deliverability=False para não consultar DNS/MX (projeto offline).

Validação de domínio: apenas estrutural (labels + TLD 2–24 chars), sem tldextract nem cache.
Cache apenas para e-mail; registro de motivos de rejeição.
Autoria: AnswrSe3kr
"""
import re

# 📐 Regex básica de sintaxe (filtro rápido de lixo) — sem dependências, rápido
# Não verifica se o domínio existe. Alinhada ao extrator.
# Local part: atext (RFC 5322) ou quoted "..."; domínio: labels + TLD 2+
BASIC_EMAIL_RE = re.compile(
    r"^"
    r'(?:"[^"]*"|[a-zA-Z0-9!#$%&\'*+/=?^_`{|}~.-]+)'
    r"@"
    r"[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)*"
    r"\.[a-zA-Z]{2,}"
    r"$",
    re.IGNORECASE,
)

# 📦 Cache: email -> (válido: bool, normalizado ou None)
_email_cache: dict[str, tuple[bool, str | None]] = {}
# Rejeições para estatísticas: motivo -> contagem
rejection_reasons: dict[str, int] = {}


# 🔧 Validação com regex avançado (email-validator: sintaxe + normalização, sem DNS)
def _use_email_validator(email: str) -> tuple[bool, str | None]:
    """
    Usa email-validator se disponível: sintaxe + normalização (sem DNS).
    check_deliverability=False: não consulta MX/DNS — projeto funciona offline.
    Fallback: se a biblioteca não estiver instalada, usa apenas regex (BASIC_EMAIL_RE).
    Retorna (válido, normalizado).
    """
    try:
        from email_validator import validate_email
        v = validate_email(email, check_deliverability=False)
        return True, v.normalized
    except ImportError:
        return True, email.lower() if BASIC_EMAIL_RE.match(email) else None
    except Exception:
        return False, None


# ✅ Validação de e-mail (regex avançado, com cache)
def validate_email_cached(email: str) -> tuple[bool, str | None]:
    """
    Valida e-mail: regex avançado (regex + email-validator se disponível).
    Retorna (válido, normalizado ou None).
    Rejeitados: motivo registrado em rejection_reasons.
    """
    global rejection_reasons
    if not email or not email.strip():
        rejection_reasons["vazio"] = rejection_reasons.get("vazio", 0) + 1
        return False, None
    email = email.strip().lower()
    if email in _email_cache:
        return _email_cache[email]

    if not BASIC_EMAIL_RE.match(email):
        rejection_reasons["sintaxe"] = rejection_reasons.get("sintaxe", 0) + 1
        _email_cache[email] = (False, None)
        return False, None

    ok, normalized = _use_email_validator(email)
    if not ok:
        rejection_reasons["validator"] = rejection_reasons.get("validator", 0) + 1
        _email_cache[email] = (False, None)
        return False, None

    norm = normalized or email
    _email_cache[email] = (True, norm)
    return True, norm


# 🌐 Extração de domínio
def get_domain(email: str) -> str:
    """Extrai domínio do e-mail (parte após @)."""
    if "@" in email:
        return email.split("@", 1)[1].strip().lower().rstrip(".")
    return ""


# Regex estrutural de domínio: ≥2 labels, cada label alfanumérico/hífen, TLD 2–24 chars
_DOMAIN_STRUCTURAL_RE = re.compile(
    r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
    r"(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+$"
)


def _validate_domain_structural(domain: str) -> tuple[bool, str | None]:
    """
    Validação estrutural de domínio (sem tldextract).
    Aceita domínios com ≥2 labels e TLD entre 2 e 24 caracteres (ex.: .com.br, gmail.com).
    Retorna (válido, motivo_rejeição ou None).
    """
    if ".." in domain:
        return False, "pontos consecutivos"
    if not _DOMAIN_STRUCTURAL_RE.match(domain):
        return False, "formato inválido"
    parts = domain.split(".")
    tld = parts[-1] if parts else ""
    if len(parts) >= 2 and len(tld) >= 2 and len(tld) <= 24:
        return True, None
    return False, "sem domínio ou TLD válido"


# 🌐 Validação de domínio (apenas estrutural, sem tldextract nem cache)
def validate_domain_cached(domain: str) -> tuple[bool, str | None]:
    """
    Valida domínio por estrutura (labels + TLD 2–24 chars).
    Sem tldextract nem cache; sempre reavalia.
    Retorna (válido, motivo_rejeição ou None).
    """
    if not domain or not domain.strip():
        return False, "domínio vazio"
    domain = domain.strip().lower().rstrip(".")
    return _validate_domain_structural(domain)


# 🧹 Limpeza de cache de e-mail (útil para testes)
def clear_caches() -> None:
    """Limpa cache de e-mail e rejection_reasons (útil para testes)."""
    global _email_cache, rejection_reasons
    _email_cache.clear()
    rejection_reasons.clear()
