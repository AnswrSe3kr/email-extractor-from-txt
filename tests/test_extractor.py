"""
📧 Testes do extrator: regex ampla, normalização (mailto, <>, quoted, atext).
Autoria: AnswrSe3kr
"""

# 📁 Path e imports
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from email_extractor.core.extractor import (
    _normalize_candidate,
    extract_and_count,
)


def test_regex_captures_plain():
    """Captura user@domain.tld."""
    lines = [(1, "Contact: user@example.com")]
    counts, _ = extract_and_count(lines)
    assert "user@example.com" in counts


def test_regex_captures_mailto():
    """Captura mailto:user@domain.tld."""
    lines = [(1, "mailto:admin@empresa.com.br")]
    counts, _ = extract_and_count(lines)
    assert "admin@empresa.com.br" in counts


def test_regex_captures_angle_brackets():
    """Captura <user@domain.tld>."""
    lines = [(1, "Nome <nome@dominio.co.uk>")]
    counts, _ = extract_and_count(lines)
    assert "nome@dominio.co.uk" in counts


def test_regex_captures_plus_tag():
    """Captura local part com + (atext)."""
    lines = [(1, "user+tag@gmail.com")]
    counts, _ = extract_and_count(lines)
    assert "user+tag@gmail.com" in counts


def test_normalize_quoted_local():
    """Normaliza local part entre aspas: espaços viram ponto."""
    raw = '"user name"@domain.com'
    out = _normalize_candidate(raw)
    assert out == "user.name@domain.com"


def test_normalize_strips_angle_brackets():
    """Normalização remove < e >."""
    raw = "<user@domain.com>"
    out = _normalize_candidate(raw)
    assert out == "user@domain.com"


def test_normalize_strips_email_prefix():
    """Normalização remove prefixo email= (ex.: email=nf@... → nf@...)."""
    raw = "email=nf@tslogistica.com.br"
    out = _normalize_candidate(raw)
    assert out == "nf@tslogistica.com.br"
    raw2 = "E-mail=contato@empresa.com"
    out2 = _normalize_candidate(raw2)
    assert out2 == "contato@empresa.com"


def test_regex_does_not_capture_invalid():
    """Não captura lixo óbvio."""
    lines = [(1, "not an email and @nodomain")]
    counts, _ = extract_and_count(lines)
    assert len(counts) == 0
