"""
🧹 Sanitização de nomes de arquivos e strings.
Remoção de caracteres inválidos, consolidação de hífens.
Autoria: AnswrSe3kr
"""
import re

from .exceptions import InvalidFileError


# 📁 Sanitização de nome para pasta de saída
def sanitize_filename(name: str, max_length: int = 100) -> str:
    """
    Sanitiza nome para uso em pasta de saída.
    - Remove caracteres inválidos <>:"/\\|?*
    - Substitui espaços por hífens
    - Consolida hífens múltiplos
    - Limita comprimento.
    """
    if not name or not name.strip():
        raise InvalidFileError("Nome de arquivo vazio ou inválido.")
    # Remover extensão se presente
    base = name.rsplit(".", 1)[0] if "." in name else name
    # Caracteres inválidos em nomes de pasta
    invalid = r'[<>:"/\\|?*\x00-\x1f]'
    cleaned = re.sub(invalid, "", base)
    cleaned = re.sub(r"\s+", "-", cleaned)
    cleaned = re.sub(r"-+", "-", cleaned).strip("-")
    if not cleaned:
        cleaned = "output"
    return cleaned[:max_length] if max_length else cleaned


# 🔤 Limpeza de string genérica
def clean_string(s: str) -> str:
    """Limpa string: strip e normalização básica."""
    if s is None:
        return ""
    return " ".join(s.split())
