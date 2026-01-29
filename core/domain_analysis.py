"""
🌐 Análise de domínios (estatísticas, agrupamento).
Suporte para relatório de domínios. Sem dependência de rede.
Autoria: AnswrSe3kr
"""


def domain_stats(by_domain: dict[str, list[str]]) -> list[tuple[str, int]]:
    """Retorna lista (domínio, quantidade) ordenada por quantidade decrescente."""
    items = [(d, len(emails)) for d, emails in by_domain.items()]
    return sorted(items, key=lambda x: -x[1])


def top_domains(by_domain: dict[str, list[str]], n: int = 5) -> list[tuple[str, int]]:
    """Top N domínios por quantidade de e-mails."""
    return domain_stats(by_domain)[:n]
