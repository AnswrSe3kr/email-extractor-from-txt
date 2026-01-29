"""
📧 Extração de e-mails do texto.
Regex de captura ampla (RFC-like), normalização. Não valida, apenas extrai.
Autoria: AnswrSe3kr
"""
import re

# 📐 Regex RFC 5322 / RFC 6531
from collections import defaultdict

# RFC 5322 / RFC 6531: captura ampla
# - mailto:, ângulo <...>, local part entre aspas ou atext
# - atext: a-zA-Z0-9!#$%&'*+-/=?^_`{|}~. (e ponto no meio)
# - quoted: "..." com qualquer caractere exceto "
# - domínio: labels com hífen, TLD 2+ caracteres (incl. .co.uk, .com.br)
EMAIL_CAPTURE = re.compile(
    r"(?:mailto:\s*)?"
    r"(?:<\s*)?"
    r"("
    r'(?:'
    r'"[^"]*"'
    r"|"
    r"[a-zA-Z0-9!#$%&'*+/=?^_`{|}~.-]+"
    r')'
    r"@"
    r"[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)*"
    r"\.[a-zA-Z]{2,}"
    r")"
    r"(?:\s*>)?",
    re.IGNORECASE,
)


# Prefixos comuns tipo chave=valor (ex.: email=nf@domínio.tld → nf@domínio.tld)
_PREFIX_EMAIL_RE = re.compile(
    r"^(?:email|e-mail|mail)\s*=\s*",
    re.IGNORECASE,
)


# 🔧 Normalização (mailto, <>, email=, quoted, lowercase)
def _normalize_candidate(raw: str) -> str:
    """Remove mailto:, <>, email=, querystring, aspas do local part, pontuação colada, lowercase."""
    s = raw.strip()
    if s.startswith("mailto:"):
        s = s[7:].strip()
    s = s.lstrip("<").rstrip(">").strip()
    # Remover prefixo email= / e-mail= (ex.: email=nf@... → nf@...)
    s = _PREFIX_EMAIL_RE.sub("", s).strip()
    if "?" in s:
        s = s.split("?")[0].strip()
    # Remover aspas do local part (quoted): "user name" -> user.name
    if s.startswith('"') and "@" in s:
        local, _, domain = s.partition("@")
        if local.endswith('"'):
            local = local[1:-1].replace(" ", ".").replace("..", ".")
        s = f"{local}@{domain}"
    s = s.lower()
    s = re.sub(r"[,;]\s*$", "", s)
    s = s.strip()
    return s


# 📤 Extração por linha
def extract_candidates(lines: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """
    Para cada linha, extrai candidatos a e-mail (normalizados).
    Retorna lista de (número_linha, candidato).
    """
    result: list[tuple[int, str]] = []
    seen_per_line: set[str] = set()
    for line_no, text in lines:
        seen_per_line.clear()
        for match in EMAIL_CAPTURE.finditer(text):
            cand = _normalize_candidate(match.group(1))
            if cand and cand not in seen_per_line:
                seen_per_line.add(cand)
                result.append((line_no, cand))
    return result


# 📊 Extração com contagem e referências de linha
def extract_and_count(
    lines: list[tuple[int, str]],
) -> tuple[dict[str, int], dict[str, set[int]]]:
    """
    Extrai candidatos e retorna:
    - counts: e-mail -> número de ocorrências
    - line_refs: e-mail -> set de números de linha
    """
    counts: dict[str, int] = defaultdict(int)
    line_refs: dict[str, set[int]] = defaultdict(set)
    for line_no, text in lines:
        for match in EMAIL_CAPTURE.finditer(text):
            cand = _normalize_candidate(match.group(1))
            if cand:
                counts[cand] += 1
                line_refs[cand].add(line_no)
    return dict(counts), dict(line_refs)
