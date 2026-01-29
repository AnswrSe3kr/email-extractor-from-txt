"""
📊 Geração do report.html — design Apple-like premium.
CSS inline, tabelas sortáveis, filtros JS, E-mails por domínio com toggle.
Autoria: AnswrSe3kr
"""
import html as html_lib
from datetime import datetime
from pathlib import Path
from typing import Any

from ..config import AUTHOR, VERSION
from ..core.exceptions import OutputIOError

# 📌 Descrições dos padrões para a seção "Tipos de Padrões Detectados"
PATTERN_DESCRIPTIONS: dict[str, str] = {
    "nome.sobrenome": "E-mails pessoais com formato nome.sobrenome",
    "servico": "E-mails de serviços (sac, atendimento, cobrança)",
    "outro": "Outros padrões não categorizados",
    "outros": "Outros padrões não categorizados",
    "nfe": "E-mails relacionados a notas fiscais (nfe, nf, fiscal)",
    "fiscal": "E-mails relacionados a notas fiscais (nfe, nf, fiscal)",
    "nome123": "E-mails com formato nome seguido de números",
    "generic": "E-mails genéricos (contato, info, suporte)",
    "nome": "E-mail com apenas nome",
    "inicial.sobrenome": "Formato inicial.sobrenome",
    "nome-sobrenome": "Formato nome-sobrenome",
}


# 🔧 Helpers (escape, timestamp, CSS)
def _esc(s: str) -> str:
    """Escape HTML para exibição segura."""
    return html_lib.escape(str(s))


def _format_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _css_block() -> str:
    """CSS idêntico ao DIRETRIZES/report.html."""
    return """
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', 'Helvetica Neue', 'Segoe UI', Roboto, Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            background-attachment: fixed;
            min-height: 100vh;
            padding: 40px 20px;
            color: #1d1d1f;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }
        .container { max-width: 1200px; margin: 0 auto; }
        .card {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: saturate(180%) blur(20px);
            -webkit-backdrop-filter: saturate(180%) blur(20px);
            border-radius: 24px;
            padding: 40px;
            margin-bottom: 32px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.07), 0 10px 15px rgba(0,0,0,0.1), 0 20px 25px rgba(0,0,0,0.05);
            border: 1px solid rgba(255, 255, 255, 0.3);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        .card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 12px rgba(0,0,0,0.1), 0 15px 20px rgba(0,0,0,0.12), 0 25px 35px rgba(0,0,0,0.08);
        }
        h1 {
            font-size: 3em;
            font-weight: 700;
            margin-bottom: 16px;
            letter-spacing: -0.02em;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            line-height: 1.1;
        }
        h2 { font-size: 2em; font-weight: 600; margin: 32px 0 24px 0; color: #1d1d1f; letter-spacing: -0.01em; line-height: 1.2; }
        h3 { font-size: 1.4em; font-weight: 600; margin: 24px 0 12px 0; color: #424245; letter-spacing: -0.005em; }
        table { width: 100%; border-collapse: collapse; margin: 24px 0; border-radius: 12px; overflow: hidden; }
        th {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 16px 20px;
            text-align: left;
            cursor: pointer;
            user-select: none;
            font-weight: 600;
            font-size: 0.95em;
            letter-spacing: 0.01em;
            transition: all 0.2s ease;
        }
        th:hover { background: linear-gradient(135deg, #764ba2 0%, #667eea 100%); transform: scale(1.01); }
        td { padding: 14px 20px; border-bottom: 1px solid rgba(0,0,0,0.06); transition: background-color 0.2s ease; }
        tr { transition: all 0.2s ease; }
        tr:hover { background: rgba(102, 126, 234, 0.05); transform: scale(1.001); }
        tr:last-child td { border-bottom: none; }
        .filter-bar {
            margin: 24px 0;
            padding: 20px;
            background: rgba(248, 249, 250, 0.8);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            border: 1px solid rgba(0, 0, 0, 0.06);
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            align-items: center;
        }
        input[type="text"], select {
            padding: 12px 16px;
            border: 1px solid rgba(0, 0, 0, 0.1);
            border-radius: 12px;
            font-size: 14px;
            font-family: inherit;
            background: rgba(255, 255, 255, 0.9);
            transition: all 0.2s ease;
            outline: none;
            min-width: 200px;
        }
        input[type="text"]:focus, select:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            background: rgba(255, 255, 255, 1);
        }
        input[type="text"]::placeholder { color: #86868b; }
        .footer { text-align: center; padding: 32px 20px; color: #86868b; font-size: 0.9em; line-height: 1.6; }
        .hash {
            font-family: 'SF Mono', 'Monaco', 'Menlo', 'Consolas', monospace;
            background: rgba(0, 0, 0, 0.04);
            padding: 8px 12px;
            border-radius: 8px;
            word-break: break-all;
            font-size: 0.85em;
            display: inline-block;
            margin-top: 8px;
            border: 1px solid rgba(0, 0, 0, 0.06);
        }
        p { line-height: 1.6; color: #424245; }
        @media (max-width: 768px) {
            body { padding: 20px 10px; }
            .card { padding: 24px; border-radius: 20px; }
            h1 { font-size: 2em; }
            h2 { font-size: 1.6em; }
            .filter-bar { flex-direction: column; }
            input[type="text"], select { width: 100%; }
        }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
        .card { animation: fadeIn 0.5s ease-out; }
        .card:nth-child(1) { animation-delay: 0.1s; }
        .card:nth-child(2) { animation-delay: 0.2s; }
        .card:nth-child(3) { animation-delay: 0.3s; }
        .card:nth-child(4) { animation-delay: 0.4s; }
        .card:nth-child(5) { animation-delay: 0.5s; }
    """


def generate_report(
    output_path: Path,
    analysis: dict[str, Any],
    source_filename: str,
    file_hash: str,
) -> None:
    """
    Gera report.html com estrutura e estilo do DIRETRIZES/report.html:
    cabeçalho hero, Top 5 Domínios, Lista de E-mails (filtros), E-mails por Domínio (toggle),
    Análise de Padrões, Classificação, footer.
    """
    ts = _format_timestamp()
    total_occ = analysis.get("total_occurrences", 0)
    unique_emails = analysis.get("unique_emails", 0)
    unique_domains = analysis.get("unique_domains", 0)
    top_domains = analysis.get("top_10_domains", [])[:5]
    by_domain = analysis.get("by_domain", {})
    by_class = analysis.get("by_class", {})
    analysis.get("percent_by_class", {})
    occurrences_by_class = analysis.get("occurrences_by_class", {})
    email_counts = analysis.get("email_counts", {})
    top_prefixes = analysis.get("top_10_prefixes", [])[:15]
    prefix_patterns = analysis.get("prefix_patterns", {})
    length_stats = analysis.get("length_stats", {})
    generic_risk_prefix_emails = analysis.get("generic_risk_prefix_emails", [])

    sorted_emails = sorted(email_counts.keys())
    domain_options = sorted(by_domain.keys())
    total_pattern_occ = sum(prefix_patterns.values()) or 1

    parts = [
        "<!DOCTYPE html>",
        '<html lang="pt-BR">',
        "<head>",
        '<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
        "<title>Email Extractor - Relatório</title>",
        "<style>" + _css_block() + "</style>",
        "</head>",
        "<body>",
        '<div class="container">',
        # Hero card
        '<div class="card" style="background: linear-gradient(135deg, rgba(102, 126, 234, 0.95) 0%, rgba(118, 75, 162, 0.95) 100%); color: white; border: none;">',
        '<div style="display: flex; align-items: center; gap: 20px; flex-wrap: wrap;">',
        '<div style="flex: 1; min-width: 300px;">',
        '<h1 style="color: white; -webkit-text-fill-color: white; background: none; margin-bottom: 12px;">📊 Relatório de Extração de E-mails</h1>',
        '<div style="opacity: 0.95; font-size: 0.95em; line-height: 1.8;">',
        f'<div style="margin-bottom: 8px;"><strong>📄</strong> {_esc(source_filename)}</div>',
        f'<div style="margin-bottom: 8px;"><strong>🕐</strong> {_esc(ts)}</div>',
        '<div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid rgba(255,255,255,0.2);">',
        f'<div style="font-size: 0.85em; font-family: \'SF Mono\', Monaco, monospace; word-break: break-all; opacity: 0.9;"><strong>🔐</strong> {_esc(file_hash)}</div></div></div>',
        "</div>",
        '<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; min-width: 300px;">',
        '<div style="background: rgba(255,255,255,0.2); backdrop-filter: blur(10px); padding: 20px; border-radius: 16px; text-align: center; border: 1px solid rgba(255,255,255,0.3);">',
        f'<div style="font-size: 2em; font-weight: 700; margin-bottom: 4px;">{total_occ}</div><div style="font-size: 0.85em; opacity: 0.95;">Ocorrências</div></div>',
        '<div style="background: rgba(255,255,255,0.2); backdrop-filter: blur(10px); padding: 20px; border-radius: 16px; text-align: center; border: 1px solid rgba(255,255,255,0.3);">',
        f'<div style="font-size: 2em; font-weight: 700; margin-bottom: 4px;">{unique_emails}</div><div style="font-size: 0.85em; opacity: 0.95;">E-mails Únicos</div></div>',
        '<div style="background: rgba(255,255,255,0.2); backdrop-filter: blur(10px); padding: 20px; border-radius: 16px; text-align: center; border: 1px solid rgba(255,255,255,0.3);">',
        f'<div style="font-size: 2em; font-weight: 700; margin-bottom: 4px;">{unique_domains}</div><div style="font-size: 0.85em; opacity: 0.95;">Domínios</div></div>',
        "</div></div></div>",
        # Top 5 Domínios
        '<div class="card">',
        "<h2>🌐 Top 5 Domínios</h2>",
        "<table><thead><tr><th>Rank</th><th>Domínio</th><th onclick=\"sortTable(this.closest('table'), 2)\" style=\"cursor: pointer;\">Quantidade</th></tr></thead><tbody>",
    ]
    medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"]
    for i, (dom, count) in enumerate(top_domains):
        parts.append(f"<tr><td>{medals[i] if i < 5 else i + 1}</td><td>{_esc(dom)}</td><td>{count}</td></tr>")
    parts.append("</tbody></table></div>")

    # Lista de E-mails (filtros como DIRETRIZES)
    parts.append('<div class="card">')
    parts.append("<h2>📧 Lista de E-mails</h2>")
    parts.append('<div class="filter-bar">')
    parts.append(
        '<input type="text" id="search-email" placeholder="Buscar e-mail..." data-table="emails-table" '
        'oninput="filterTable(\'emails-table\', this.value, document.getElementById(\'domain-filter\').value, document.getElementById(\'type-filter\').value)">'
    )
    parts.append('<select id="domain-filter" data-table="emails-table" data-filter="domain" onchange="filterTable(\'emails-table\', document.getElementById(\'search-email\').value, this.value, document.getElementById(\'type-filter\').value)">')
    parts.append("<option value=\"\">Todos os domínios</option>")
    for d in domain_options:
        parts.append(f'<option value="{_esc(d)}">{_esc(d)}</option>')
    parts.append("</select>")
    parts.append(
        '<select id="type-filter" data-table="emails-table" data-filter="type" onchange="filterTable(\'emails-table\', document.getElementById(\'search-email\').value, document.getElementById(\'domain-filter\').value, this.value)">'
    )
    parts.append("<option value=\"\">Todos os tipos</option>")
    for cls in sorted(by_class.keys()):
        parts.append(f'<option value="{_esc(cls)}">{_esc(cls)}</option>')
    parts.append("</select></div>")
    parts.append('<table id="emails-table"><thead><tr>')
    parts.append('<th onclick="sortTable(this.closest(\'table\'), 0)">E-mail</th>')
    parts.append('<th onclick="sortTable(this.closest(\'table\'), 1)">Ocorrências</th>')
    parts.append("<th>Domínio</th><th>Tipo</th></tr></thead><tbody>")

    email_to_class: dict[str, str] = {}
    for cls, emails in by_class.items():
        for e in emails:
            email_to_class[e] = cls
    for email in sorted_emails:
        count = email_counts.get(email, 1)
        domain = email.split("@", 1)[1] if "@" in email else ""
        cls = email_to_class.get(email, "corporate")
        parts.append(f'<tr data-type="{_esc(cls)}"><td>{_esc(email)}</td><td>{count}</td><td>{_esc(domain)}</td><td>{_esc(cls)}</td></tr>')
    parts.append("</tbody></table></div>")

    # E-mails por Domínio (toggle como DIRETRIZES)
    domain_list = sorted(by_domain.keys(), key=lambda d: -len(by_domain[d]))[:15]
    parts.append('<div class="card"><h2>🌐 E-mails por Domínio</h2>')
    avg_per_domain = round(unique_emails / unique_domains, 1) if unique_domains else 0
    parts.append('<div style="margin-top: 20px; margin-bottom: 24px;"><div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px;">')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 16px; border-radius: 12px; text-align: center; border: 1px solid rgba(102,126,234,0.2);"><div style="font-size: 1.8em; font-weight: 700; color: #667eea; margin-bottom: 4px;">{unique_domains}</div><div style="color: #666; font-size: 0.9em;">Domínios Únicos</div></div>')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 16px; border-radius: 12px; text-align: center; border: 1px solid rgba(102,126,234,0.2);"><div style="font-size: 1.8em; font-weight: 700; color: #667eea; margin-bottom: 4px;">{unique_emails}</div><div style="color: #666; font-size: 0.9em;">Total de E-mails</div></div>')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 16px; border-radius: 12px; text-align: center; border: 1px solid rgba(102,126,234,0.2);"><div style="font-size: 1.8em; font-weight: 700; color: #667eea; margin-bottom: 4px;">{avg_per_domain}</div><div style="color: #666; font-size: 0.9em;">Média por Domínio</div></div></div></div>')
    parts.append('<div style="margin-top: 24px;"><h3>📋 Lista de Domínios (Top 15)</h3>')
    parts.append('<p style="color: #666; font-size: 14px; margin-bottom: 15px;">Clique em uma linha para ver os e-mails do domínio. Domínios ordenados por quantidade de e-mails.</p>')
    parts.append('<table><thead><tr><th style="width: 60px;">Rank</th><th onclick="sortTable(this.closest(\'table\'), 1)" style="cursor: pointer;">Domínio</th><th onclick="sortTable(this.closest(\'table\'), 2)" style="cursor: pointer; text-align: center;">Quantidade</th><th style="width: 100px; text-align: center;">Ações</th></tr></thead><tbody>')

    for rank, domain in enumerate(domain_list, 1):
        emails_list = sorted(by_domain[domain])
        n_emails = len(emails_list)
        label = "1 e-mail" if n_emails == 1 else f"{n_emails} e-mails"
        dom_id = "domain-" + domain.replace(".", "-").replace("@", "-")
        # Escape domain for JS string in onclick
        dom_js = _esc(domain).replace("\\", "\\\\").replace("'", "\\'")
        parts.append(f'<tr onclick="toggleDomain(\'{dom_js}\')" style="cursor: pointer;"><td style="font-weight: 600; color: #667eea;">#{rank}</td><td style="font-weight: 500;">{_esc(domain)}</td><td style="text-align: center;"><span style="background: rgba(102,126,234,0.1); padding: 4px 12px; border-radius: 12px; font-weight: 600; color: #667eea;">{label}</span></td><td style="text-align: center;"><span style="color: #86868b; font-size: 0.9em;">▼ Detalhes</span></td></tr>')
        parts.append(f'<tr id="{_esc(dom_id)}" style="display: none; background: rgba(102,126,234,0.03);"><td colspan="4" style="padding: 20px;"><div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px;">')
        for e in emails_list:
            parts.append(f'<div style="background: rgba(255,255,255,0.6); padding: 10px 14px; border-radius: 8px; border-left: 3px solid #667eea; font-family: \'SF Mono\', Monaco, monospace; font-size: 0.9em;">{_esc(e)}</div>')
        parts.append("</div></td></tr>")
    parts.append("</tbody></table></div>")
    parts.append(
        '<p style="margin-top: 20px; color: #86868b; font-size: 0.9em; text-align: center;">'
        f"Mostrando top 15 de {unique_domains} domínios encontrados</p></div>"
    )

    # Departamentos identificados (análise por setor: Atendimento, Comercial, Financeiro, etc.)
    by_department = analysis.get("by_department", {})
    generic_contact_emails = analysis.get("generic_contact_emails", [])
    if by_department:
        parts.append('<div class="card"><h2>🏢 Departamentos identificados</h2>')
        parts.append('<p style="color: #666; font-size: 14px; margin-bottom: 15px;">E-mails agrupados por setor (parte local antes do @). Use setores específicos (comercial@, suporte@, financeiro@) em vez de apenas contato@ ou info@ para melhor rastreabilidade.</p>')
        parts.append('<table><thead><tr><th>Departamento / Setor</th><th onclick="sortTable(this.closest(\'table\'), 1)" style="cursor: pointer; text-align: center;">Quantidade</th></tr></thead><tbody>')
        for dept, emails in by_department.items():
            qty = len(emails)
            parts.append(f'<tr><td>{_esc(dept)}</td><td style="text-align: center;">{qty}</td></tr>')
        parts.append("</tbody></table>")
        if generic_contact_emails:
            parts.append('<p style="margin-top: 16px; color: #856404; font-size: 13px;"><strong>💡 Contato genérico (contato@, info@):</strong> considere setores específicos (comercial@, suporte@, financeiro@) para melhor identificação dos departamentos.</p>')
        parts.append("</div>")

    # toggleDomain script (como DIRETRIZES)
    parts.append("""
    <script>
    function toggleDomain(domain) {
        var domainId = 'domain-' + domain.replace(/\\./g, '-').replace(/@/g, '-');
        var row = document.getElementById(domainId);
        if (row) {
            row.style.display = row.style.display === 'none' ? 'table-row' : 'none';
            var prev = row.previousElementSibling;
            if (prev) {
                var toggleText = prev.querySelector('td:last-child span');
                if (toggleText) toggleText.textContent = row.style.display === 'none' ? '▼ Detalhes' : '▲ Ocultar';
            }
        }
    }
    </script>
    """)

    # Análise de Padrões (como DIRETRIZES: Top 15, Estatísticas, Tipos, Distribuição)
    parts.append('<div class="card"><h2>🧠 Análise de Padrões</h2>')
    parts.append('<div style="margin-top: 20px;"><h3>🏆 Top 15 Padrões de Local Part</h3>')
    parts.append('<p style="color: #666; font-size: 14px; margin-bottom: 15px;">Padrões mais comuns identificados na parte local (antes do @) dos e-mails.</p>')
    parts.append('<table><thead><tr><th onclick="sortTable(this.closest(\'table\'), 0)" style="cursor: pointer;">Padrão</th><th onclick="sortTable(this.closest(\'table\'), 1)" style="cursor: pointer;">Ocorrências</th><th onclick="sortTable(this.closest(\'table\'), 2)" style="cursor: pointer;">Percentual</th></tr></thead><tbody>')
    for pat, occ in top_prefixes:
        pct = round(100 * occ / total_pattern_occ, 1) if total_pattern_occ else 0
        parts.append(f"<tr><td>{_esc(pat)}</td><td>{occ}</td><td>{pct}%</td></tr>")
    parts.append("</tbody></table></div>")

    avg_len = length_stats.get("avg", 0)
    avg_local = length_stats.get("avg_local", 0)
    min_len = length_stats.get("min", 0)
    max_len = length_stats.get("max", 0)
    parts.append('<div style="margin-top: 20px;"><h3>📏 Estatísticas de Comprimento</h3>')
    parts.append('<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-top: 15px;">')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 15px; border-radius: 12px; text-align: center;"><div style="font-size: 24px; font-weight: bold; color: #667eea;">{avg_len}</div><div style="color: #666; font-size: 14px;">Comprimento Médio (E-mail)</div></div>')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 15px; border-radius: 12px; text-align: center;"><div style="font-size: 24px; font-weight: bold; color: #667eea;">{avg_local}</div><div style="color: #666; font-size: 14px;">Comprimento Médio (Local Part)</div></div>')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 15px; border-radius: 12px; text-align: center;"><div style="font-size: 24px; font-weight: bold; color: #667eea;">{min_len}</div><div style="color: #666; font-size: 14px;">Comprimento Mínimo</div></div>')
    parts.append(f'<div style="background: rgba(102,126,234,0.1); padding: 15px; border-radius: 12px; text-align: center;"><div style="font-size: 24px; font-weight: bold; color: #667eea;">{max_len}</div><div style="color: #666; font-size: 14px;">Comprimento Máximo</div></div></div></div>')

    parts.append('<div style="margin-top: 30px;"><h3>📚 Tipos de Padrões Detectados</h3>')
    parts.append('<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px; margin-top: 15px;">')
    for pat, occ in top_prefixes:
        pct = round(100 * occ / total_pattern_occ, 1) if total_pattern_occ else 0
        desc = PATTERN_DESCRIPTIONS.get(pat, "Padrão identificado na parte local do e-mail.")
        parts.append(f'<div style="background: rgba(255,255,255,0.6); padding: 15px; border-radius: 12px; border-left: 4px solid #667eea;"><div style="font-weight: bold; color: #333; margin-bottom: 5px;">{_esc(pat)}</div><div style="color: #666; font-size: 13px; margin-bottom: 8px;">{_esc(desc)}</div><div style="color: #667eea; font-weight: bold;">{occ} ocorrências ({pct}%)</div></div>')
    parts.append("</div></div>")

    parts.append('<div style="margin-top: 30px;"><h3>📊 Distribuição Completa de Padrões</h3>')
    parts.append('<p style="color: #666; font-size: 14px; margin-bottom: 15px;">Todos os padrões identificados e suas respectivas ocorrências.</p>')
    parts.append('<div style="max-height: 400px; overflow-y: auto;"><table><thead><tr><th onclick="sortTable(this.closest(\'table\'), 0)" style="cursor: pointer;">Padrão</th><th onclick="sortTable(this.closest(\'table\'), 1)" style="cursor: pointer;">Ocorrências</th><th onclick="sortTable(this.closest(\'table\'), 2)" style="cursor: pointer;">Percentual</th></tr></thead><tbody>')
    for pat, occ in top_prefixes:
        pct = round(100 * occ / total_pattern_occ, 1) if total_pattern_occ else 0
        parts.append(f"<tr><td>{_esc(pat)}</td><td>{occ}</td><td>{pct}%</td></tr>")
    parts.append("</tbody></table></div></div></div>")

    # Classificação de E-mails (quantidade = ocorrências, percentual = % do total de ocorrências)
    parts.append('<div class="card"><h2>🧠 Classificação de E-mails</h2>')
    parts.append("<table><thead><tr><th>Tipo</th><th onclick=\"sortTable(this.closest('table'), 1)\" style=\"cursor: pointer;\">Quantidade</th><th>Percentual</th></tr></thead><tbody>")
    for cls in sorted(by_class.keys()):
        occ = occurrences_by_class.get(cls, 0)
        pct = round(100 * occ / total_occ, 1) if total_occ else 0
        parts.append(f"<tr><td>{_esc(cls)}</td><td>{occ}</td><td>{pct}%</td></tr>")
    parts.append("</tbody></table></div>")

    # Prefixos genéricos de risco (adm@, info@, etc.) — revisar para reduzir SPAM
    if generic_risk_prefix_emails:
        parts.append('<div class="card">')
        parts.append("<h2>⚠️ Prefixos genéricos de risco</h2>")
        parts.append("<p style=\"color: #666; margin-bottom: 16px;\">E-mails com parte local muito genérica (ex: adm@, info@, contact@) atraem mais SPAM. <strong>Como melhorar:</strong> use setores específicos (comercial@, suporte@, financeiro@, rh@) em vez de apenas contato@ ou info@ — assim a análise identifica melhor os departamentos e reduz risco.</p>")
        parts.append("<table><thead><tr><th>E-mail</th><th>Ocorrências</th></tr></thead><tbody>")
        for email in sorted(generic_risk_prefix_emails):
            count = email_counts.get(email, 1)
            parts.append(f"<tr><td>{_esc(email)}</td><td>{count}</td></tr>")
        parts.append("</tbody></table></div>")

    # Footer (como DIRETRIZES)
    parts.append('<div class="card footer">')
    parts.append(f"<p>Gerado em: {_esc(ts)}</p>")
    parts.append(f'<p style="margin-top: 10px;">🔐 Hash SHA-256 do arquivo original:<br><span class="hash">{_esc(file_hash)}</span></p>')
    parts.append('<div style="margin-top: 20px; padding-top: 20px; border-top: 1px solid rgba(0,0,0,0.1); text-align: center;">')
    parts.append(f'<p style="font-weight: 600; margin-bottom: 4px;">Email Extractor from TXT v{VERSION}</p>')
    parts.append(f'<p style="margin: 4px 0; font-size: 0.9em; color: #666;">© 2026 {AUTHOR} - MIT License</p>')
    parts.append("</div></div></div>")

    # JS sortTable + filterTable (como DIRETRIZES)
    parts.append("""
    <script>
    function sortTable(table, column) {
        var tbody = table.querySelector('tbody');
        var rows = Array.from(tbody.querySelectorAll('tr'));
        var isAsc = table.dataset.sortOrder !== 'asc';
        rows.sort(function(a, b) {
            var aText = a.cells[column].textContent.trim();
            var bText = b.cells[column].textContent.trim();
            var aNum = parseFloat(aText);
            var bNum = parseFloat(bText);
            if (!isNaN(aNum) && !isNaN(bNum)) return isAsc ? aNum - bNum : bNum - aNum;
            return isAsc ? aText.localeCompare(bText) : bText.localeCompare(aText);
        });
        rows.forEach(function(row) { tbody.appendChild(row); });
        table.dataset.sortOrder = isAsc ? 'asc' : 'desc';
    }
    function filterTable(tableId, searchText, domainFilter, typeFilter) {
        var table = document.getElementById(tableId);
        var rows = table ? table.querySelectorAll('tbody tr') : [];
        rows.forEach(function(row) {
            var email = (row.cells[0] && row.cells[0].textContent) ? row.cells[0].textContent.toLowerCase() : '';
            var domain = email.indexOf('@') >= 0 ? email.split('@')[1] : '';
            var type = row.dataset.type || '';
            var matchesSearch = !searchText || email.indexOf(searchText.toLowerCase()) >= 0;
            var matchesDomain = !domainFilter || domain === domainFilter;
            var matchesType = !typeFilter || type === typeFilter;
            row.style.display = (matchesSearch && matchesDomain && matchesType) ? '' : 'none';
        });
    }
    </script>
    """)
    parts.append("</body></html>")

    content = "\n".join(parts)
    try:
        output_path.write_text(content, encoding="utf-8")
    except OSError as e:
        raise OutputIOError(f"Erro ao escrever report.html: {e}") from e
