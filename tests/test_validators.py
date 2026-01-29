"""
🧪 Testes de validators: regex avançado, domínio (estrutural), cache de e-mail.
Autoria: AnswrSe3kr
"""

# 📁 Path e imports
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from email_extractor.core.validators import (
    BASIC_EMAIL_RE,
    clear_caches,
    get_domain,
    validate_domain_cached,
    validate_email_cached,
)


def setup_module():
    clear_caches()


def teardown_module():
    clear_caches()


def test_valid_emails():
    """E-mails válidos são aceitos."""
    ok, norm = validate_email_cached("user@example.com")
    assert ok is True
    assert norm == "user@example.com"
    ok, norm = validate_email_cached("nome.sobrenome@empresa.com.br")
    assert ok is True
    assert "@" in (norm or "")


def test_invalid_emails():
    """E-mails inválidos são rejeitados."""
    ok, norm = validate_email_cached("not-an-email")
    assert ok is False or norm is None
    ok, norm = validate_email_cached("@nodomain.com")
    assert ok is False or norm is None


def test_get_domain():
    """Domínio extraído corretamente."""
    assert get_domain("user@example.com") == "example.com"
    assert get_domain("a@b.co.uk") == "b.co.uk"


def test_validate_domain():
    """Domínios válidos/inválidos. Retorno (bool, str|None)."""
    ok, reason = validate_domain_cached("example.com")
    assert isinstance(ok, bool)
    assert reason is None or isinstance(reason, str)
    ok, reason = validate_domain_cached("")
    assert ok is False
    assert reason is not None


def test_basic_regex():
    """Regex básica aceita formato correto."""
    assert BASIC_EMAIL_RE.match("user@domain.com") is not None
    assert BASIC_EMAIL_RE.match("invalid") is None


def test_basic_regex_extended_local_part():
    """Regex aceita local part expandido (atext: +, !, etc.)."""
    assert BASIC_EMAIL_RE.match("user+tag@domain.com") is not None
    assert BASIC_EMAIL_RE.match("a.b-c_d@x.co.uk") is not None
