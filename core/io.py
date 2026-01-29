"""
📂 Leitura de arquivos: modo normal e streaming.
Detecção de encoding (chardet), numeração de linhas.
Autoria: AnswrSe3kr
"""
from pathlib import Path

from .exceptions import EncodingError, InputFileNotFoundError, InvalidFileError

# 📁 Constantes
SUPPORTED_EXTENSION = ".txt"


# 🔤 Detecção de encoding
def detect_encoding(path: str | Path) -> str:
    """Detecta encoding do arquivo. Fallback: utf-8."""
    try:
        import chardet
        with open(path, "rb") as f:
            raw = f.read(65536)
        result = chardet.detect(raw)
        return result.get("encoding") or "utf-8"
    except Exception:
        return "utf-8"


# 📖 Leitura em memória
def read_file(path: str | Path, encoding: str | None = None) -> list[tuple[int, str]]:
    """
    Lê arquivo completo e retorna lista de (número_da_linha, conteúdo).
    Não armazena texto bruto desnecessário; apenas linhas com conteúdo relevante.
    """
    path = Path(path)
    if not path.exists():
        raise InputFileNotFoundError(f"Arquivo não encontrado: {path}")
    if not path.is_file():
        raise InvalidFileError(f"Não é um arquivo regular: {path}")
    if path.suffix.lower() != SUPPORTED_EXTENSION:
        raise InvalidFileError(f"Extensão esperada: {SUPPORTED_EXTENSION}")

    enc = encoding or detect_encoding(path)
    try:
        text = path.read_text(encoding=enc, errors="replace")
    except Exception as e:
        raise EncodingError(f"Erro ao ler arquivo: {e}") from e

    lines: list[tuple[int, str]] = []
    for i, line in enumerate(text.splitlines(), start=1):
        line = line.strip()
        if line:
            lines.append((i, line))
    return lines


# 📖 Leitura em streaming (arquivos grandes)
def read_file_streaming(path: str | Path, encoding: str | None = None):
    """
    Gerador: yield (número_da_linha, conteúdo) linha a linha.
    Para arquivos grandes.
    """
    path = Path(path)
    if not path.exists():
        raise InputFileNotFoundError(f"Arquivo não encontrado: {path}")
    if not path.is_file():
        raise InvalidFileError(f"Não é um arquivo regular: {path}")
    if path.suffix.lower() != SUPPORTED_EXTENSION:
        raise InvalidFileError(f"Extensão esperada: {SUPPORTED_EXTENSION}")

    enc = encoding or detect_encoding(path)
    try:
        with open(path, "r", encoding=enc, errors="replace") as f:
            for i, line in enumerate(f, start=1):
                line = line.strip()
                if line:
                    yield i, line
    except Exception as e:
        raise EncodingError(f"Erro ao ler arquivo: {e}") from e
