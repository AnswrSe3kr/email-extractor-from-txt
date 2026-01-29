"""
⚠️ Exceções customizadas do projeto.
Autoria: AnswrSe3kr
"""


# 🏷️ Hierarquia de erros
class EmailExtractorError(Exception):
    """Erro base do Email Extractor."""


class InputFileNotFoundError(EmailExtractorError):
    """Arquivo de entrada não encontrado."""


class InvalidFileError(EmailExtractorError):
    """Arquivo inválido (extensão, permissões, etc.)."""


class EncodingError(EmailExtractorError):
    """Erro de encoding na leitura do arquivo."""


class OutputIOError(EmailExtractorError):
    """Erro de I/O ao escrever outputs."""
