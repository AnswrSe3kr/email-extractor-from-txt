"""
🔐 Funções de hash SHA-256 para arquivo original e outputs.
Autoria: AnswrSe3kr
"""
import hashlib
from pathlib import Path


# 📄 Hash de arquivo (em chunks)
def sha256_file(path: str | Path) -> str:
    """Calcula SHA-256 de um arquivo."""
    path = Path(path)
    if not path.is_file():
        return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_content(content: bytes) -> str:
    """Calcula SHA-256 de bytes em memória."""
    return hashlib.sha256(content).hexdigest()


def sha256_string(s: str, encoding: str = "utf-8") -> str:
    """Calcula SHA-256 de uma string (UTF-8)."""
    return hashlib.sha256(s.encode(encoding)).hexdigest()
