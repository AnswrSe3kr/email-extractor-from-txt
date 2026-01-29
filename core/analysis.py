"""
📊 Análise de padrões de prefixo, classificação de e-mails, estatísticas.
Estrutura de e-mail corporativo: Parte Local (usuário) @ Domínio (.com.br).
Melhores práticas: individual (nome, nome.sobrenome, inicial.sobrenome),
setorial (contato, financeiro, suporte, rh).
Autoria: AnswrSe3kr
"""
import re
from collections import Counter, defaultdict
from typing import Any

# 📌 Parte local: usuário ou setor. Domínio: identifica empresa e país (ex: .com.br).
# Setorial (departamentos) — melhores práticas corporativas; expandido para identificação de setores
SETORIAL_PREFIXES = {
    # Atendimento e suporte
    "contato", "contact", "suporte", "support", "atendimento", "sac", "help", "helpdesk",
    # Administrativo e RH
    "rh", "admin", "administrator", "geral", "office", "dp", "recursoshumanos", "recursos_humanos",
    # Comercial e vendas
    "vendas", "sales", "comercial", "marketing", "vendas1", "comercial1",
    # Financeiro e cobrança
    "financeiro", "cobranca", "cobrança", "contas", "contasapagar", "contasareceber", "faturamento",
    # Comunicação e informação
    "info", "mail", "email", "noreply", "no-reply", "comunicacao",
    # Fiscal / NFe
    "nfe", "nf", "nf-e", "fiscal", "notafiscal", "nota-fiscal",
    # Jurídico, TI, operações
    "juridico", "legal", "ti", "tecnologia", "direcao", "diretoria",
    "projeto", "projetos", "qualidade", "expedicao", "logistica",
    "compras", "almoxarifado", "operacoes",
}

# 🏢 Mapeamento prefixo (base) → nome do departamento para análise e identificação
# Melhora a análise: agrupa e-mails por setor (Atendimento, Comercial, Financeiro, etc.)
DEPARTAMENTO_PREFIXES: dict[str, list[str]] = {
    "Atendimento": [
        "contato", "contact", "suporte", "support", "atendimento", "sac", "help", "helpdesk",
    ],
    "RH": [
        "rh", "admin", "administrator", "geral", "office", "dp",
        "recursoshumanos", "recursos_humanos",
    ],
    "Comercial": ["vendas", "sales", "comercial", "marketing", "vendas1", "comercial1"],
    "Financeiro": [
        "financeiro", "cobranca", "cobrança", "contas",
        "contasapagar", "contasareceber", "faturamento",
    ],
    "Comunicação": ["info", "mail", "email", "noreply", "no-reply", "comunicacao"],
    "Fiscal": ["nfe", "nf", "nf-e", "fiscal", "notafiscal", "nota-fiscal"],
    "Operações": [
        "juridico", "legal", "ti", "tecnologia", "direcao", "diretoria",
        "projeto", "projetos", "qualidade", "expedicao", "logistica",
        "compras", "almoxarifado", "operacoes",
    ],
}
# Contato genérico (contato@, info@): recomendar setor específico para melhor identificação
PREFIXOS_CONTATO_GERAL = {"contato", "contact", "info", "mail", "email", "geral"}
# Genérico (usa SETORIAL_PREFIXES para classificação)
GENERIC_PREFIXES = SETORIAL_PREFIXES
# NFE / NF / fiscal
FISCAL_PREFIXES = {"nfe", "nf", "nf-e", "fiscal", "notafiscal", "nota-fiscal"}
# Serviço (cobrança, atendimento)
SERVICE_PREFIXES = {"sac", "cobranca", "cobrança", "atendimento", "financeiro", "contas", "suporte"}

# Prefixos muito genéricos (evitar SPAM): expandir identificação em vez de usar só estes
PREFIXOS_GENERICOS_RISCO = {
    "adm", "admin", "administrator", "info", "contact", "mail", "email", "geral",
}

# Domínios gratuitos conhecidos (personal)
FREE_DOMAINS = {
    "gmail.com", "yahoo.com", "yahoo.com.br", "hotmail.com", "outlook.com",
    "live.com", "icloud.com", "uol.com.br", "bol.com.br", "ig.com.br",
    "terra.com.br", "globo.com", "ymail.com", "me.com", "msn.com",
}
# Domínios temporários/descartáveis conhecidos
DISPOSABLE_DOMAINS = {
    "tempmail.com", "guerrillamail.com", "10minutemail.com", "mailinator.com",
    "throwaway.email", "temp-mail.org", "fakeinbox.com", "trashmail.com",
}

CLASS_CORPORATE = "corporate"
CLASS_PERSONAL = "personal"
CLASS_TEMPORARY = "temporary"
CLASS_DISPOSABLE = "disposable"
CLASS_SUSPICIOUS = "suspicious"


# 🔧 Helpers (prefixo, classificação, melhores práticas)
def _get_prefix(email: str) -> str:
    """Retorna parte local do e-mail (antes do @)."""
    if "@" in email:
        return email.split("@", 1)[0].lower()
    return ""


def _get_department(prefix: str) -> str:
    """
    Retorna o nome do departamento para o prefixo (parte local).
    Usado para agrupar e-mails por setor (Atendimento, Comercial, Financeiro, etc.).
    """
    if not prefix:
        return "Individuais/Outros"
    base = prefix.split(".")[0].split("-")[0].split("_")[0].strip().lower()
    for dept, prefixes in DEPARTAMENTO_PREFIXES.items():
        if base in prefixes or any(base.startswith(p) for p in prefixes):
            return dept
    # Padrões individuais (nome, nome.sobrenome, etc.)
    if "." in prefix and re.match(r"^[a-z]+\.[a-z]+", prefix.lower()):
        return "Individuais/Outros"
    if re.match(r"^[a-z]\.[a-z]+$", prefix.lower()):
        return "Individuais/Outros"
    if re.match(r"^[a-z]+$", prefix.lower()) and len(prefix) >= 2:
        return "Individuais/Outros"
    return "Individuais/Outros"


def _is_generic_risk_prefix(prefix: str) -> bool:
    """
    Indica se o prefixo é muito genérico (ex: adm@, info@), atraindo SPAM.
    Melhor prática: usar setores específicos (financeiro@, suporte@) em vez de adm@ ou info@.
    """
    if not prefix:
        return False
    # Parte local exata (sem subpartes após ponto/hífen) comparada ao conjunto de risco
    base = prefix.split(".")[0].split("-")[0].split("_")[0].strip().lower()
    return base in PREFIXOS_GENERICOS_RISCO


def classify_prefix(prefix: str) -> str:
    """
    Classifica padrão do prefixo conforme melhores práticas corporativas:
    - Individual: nome@, nome.sobrenome@, inicial.sobrenome@ (ex: j.silva@empresa.com.br)
    - Setorial: contato@, financeiro@, suporte@, rh@
    - Evitar: apelidos ou números excessivos (ex: joaozinho123@)
    """
    if not prefix:
        return "outros"
    lower = prefix.lower()
    # Setorial / generic (departamentos)
    if lower in GENERIC_PREFIXES or any(
        lower.startswith(p + ".") or lower == p for p in GENERIC_PREFIXES
    ):
        return "generic"
    if lower in FISCAL_PREFIXES or any(p in lower for p in FISCAL_PREFIXES):
        return "fiscal"
    if lower in SERVICE_PREFIXES or any(p in lower for p in SERVICE_PREFIXES):
        return "servico"
    # Individual: nome.sobrenome (ponto no meio)
    if "." in lower and re.match(r"^[a-z]+\.[a-z]+", lower):
        return "nome.sobrenome"
    # Individual: inicial.sobrenome (ex: j.silva@empresa.com.br)
    if re.match(r"^[a-z]\.[a-z]+$", lower):
        return "inicial.sobrenome"
    # nome-sobrenome
    if "-" in lower and re.match(r"^[a-z]+-[a-z]+", lower):
        return "nome-sobrenome"
    # nome123 — números excessivos tendem a ser menos profissionais
    if re.search(r"\d", lower):
        return "nome123"
    # Apenas nome (ex: joao@)
    if re.match(r"^[a-z]+$", lower) and len(lower) >= 2:
        return "nome"
    return "outros"


def _follows_best_practice(prefix: str, pattern: str) -> bool:
    """
    Indica se o prefixo segue melhores práticas corporativas:
    individual (nome, nome.sobrenome, inicial.sobrenome) ou setorial;
    evita apelidos com números excessivos (ex: joaozinho123@).
    """
    if not prefix:
        return False
    lower = prefix.lower()
    # Padrões considerados profissionais
    if pattern in (
        "nome.sobrenome", "nome-sobrenome", "inicial.sobrenome",
        "nome", "generic", "fiscal", "servico",
    ):
        # Dentro do generic/servico, verificar excesso de números
        if re.search(r"\d", lower):
            return len(re.findall(r"\d", lower)) <= 2
        return True
    # nome123: aceitável com poucos dígitos (ex: joao1), não com excesso
    if pattern == "nome123":
        digit_count = len(re.findall(r"\d", lower))
        return digit_count <= 2 and len(lower) <= 20
    return False


def _risk_score_suspicious(email: str, domain: str) -> int:
    """
    Score de risco 0-100 para e-mails classificados como suspicious.
    Heurísticas: muitos dígitos no prefixo, prefixo muito longo, domínio genérico.
    """
    prefix = _get_prefix(email)
    score = 0
    digit_count = len(re.findall(r"\d", prefix))
    if digit_count > 5:
        score += min(40, digit_count * 6)
    if digit_count > 10:
        score += 20
    if len(prefix) > 30:
        score += min(30, (len(prefix) - 30))
    if len(prefix) > 20:
        score += 10
    return min(100, score + 20)


def classify_email_type(email: str, domain: str) -> str:
    """
    Classifica e-mail: corporate, personal, temporary, disposable, suspicious.
    """
    dom_lower = domain.lower()
    if dom_lower in DISPOSABLE_DOMAINS:
        return CLASS_DISPOSABLE
    if dom_lower in FREE_DOMAINS:
        return CLASS_PERSONAL
    # temporary: padrões comuns de temp
    if "temp" in dom_lower or "throwaway" in dom_lower or "10min" in dom_lower:
        return CLASS_TEMPORARY
    prefix = _get_prefix(email)
    # suspicious: muitos números, aleatoriedade
    if len(re.findall(r"\d", prefix)) > 5 or len(prefix) > 30:
        return CLASS_SUSPICIOUS
    return CLASS_CORPORATE


# 📊 Análise agregada (padrões, domínios, classes, risco)
def analyze_emails(
    email_counts: dict[str, int],
    valid_emails: set[str],
) -> dict[str, Any]:
    """
    Analisa conjunto de e-mails válidos: padrões, classificações, estatísticas.
    Retorna dicionário para relatório.
    """
    prefix_patterns: Counter = Counter()
    by_domain: dict[str, list[str]] = defaultdict(list)
    by_class: dict[str, list[str]] = defaultdict(list)
    by_department: dict[str, list[str]] = defaultdict(list)
    generic_contact_emails: list[str] = []
    lengths: list[int] = []
    local_lengths: list[int] = []
    best_practice_emails: list[str] = []
    unprofessional_prefix_emails: list[str] = []
    generic_risk_prefix_emails: list[str] = []

    suspicious_risk_scores: dict[str, int] = {}
    for email in valid_emails:
        domain = email.split("@", 1)[1] if "@" in email else ""
        prefix = _get_prefix(email)
        pattern = classify_prefix(prefix)
        occ = email_counts.get(email, 1)
        prefix_patterns[pattern] += occ
        by_domain[domain].append(email)
        cls = classify_email_type(email, domain)
        by_class[cls].append(email)
        dept = _get_department(prefix)
        by_department[dept].append(email)
        base = prefix.split(".")[0].split("-")[0].split("_")[0].strip().lower()
        if base in PREFIXOS_CONTATO_GERAL:
            generic_contact_emails.append(email)
        if _follows_best_practice(prefix, pattern):
            best_practice_emails.append(email)
        else:
            unprofessional_prefix_emails.append(email)
        if _is_generic_risk_prefix(prefix):
            generic_risk_prefix_emails.append(email)
        if cls == CLASS_SUSPICIOUS:
            suspicious_risk_scores[email] = _risk_score_suspicious(email, domain)
        lengths.append(len(email))
        local_lengths.append(len(prefix))

    total_occurrences = sum(email_counts.get(e, 1) for e in valid_emails)
    top_prefixes = prefix_patterns.most_common(15)
    top_domains = sorted(
        [(d, len(emails)) for d, emails in by_domain.items()],
        key=lambda x: -x[1],
    )[:10]
    n = len(valid_emails)
    percent_by_class = (
        {cls: round(100 * len(emails) / n, 1) for cls, emails in by_class.items()}
        if n else {}
    )

    department_counts = {dept: len(emails) for dept, emails in by_department.items()}
    by_department_sorted = {
        k: list(v) for k, v in sorted(by_department.items(), key=lambda x: (-len(x[1]), x[0]))
    }

    return {
        "total_occurrences": total_occurrences,
        "unique_emails": n,
        "unique_domains": len(by_domain),
        "prefix_patterns": dict(prefix_patterns),
        "top_10_prefixes": top_prefixes,
        "top_10_domains": top_domains,
        "by_domain": dict(by_domain),
        "by_class": {k: list(v) for k, v in by_class.items()},
        "percent_by_class": percent_by_class,
        "by_department": by_department_sorted,
        "department_counts": department_counts,
        "generic_contact_emails": generic_contact_emails,
        "suspicious_risk_scores": suspicious_risk_scores,
        "best_practice_emails": best_practice_emails,
        "unprofessional_prefix_emails": unprofessional_prefix_emails,
        "generic_risk_prefix_emails": generic_risk_prefix_emails,
        "email_counts": {e: email_counts.get(e, 1) for e in valid_emails},
        "length_stats": {
            "min": min(lengths) if lengths else 0,
            "max": max(lengths) if lengths else 0,
            "avg": round(sum(lengths) / len(lengths), 1) if lengths else 0,
            "avg_local": round(sum(local_lengths) / len(local_lengths), 1) if local_lengths else 0,
            "min_local": min(local_lengths) if local_lengths else 0,
            "max_local": max(local_lengths) if local_lengths else 0,
        },
        "occurrences_by_class": {
            cls: sum(email_counts.get(e, 1) for e in emails)
            for cls, emails in by_class.items()
        },
    }
