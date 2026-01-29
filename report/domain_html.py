"""
🌐 Geração opcional de domain_report.html — análise de domínios com design Apple-like.
Estrutura sem dependências externas. Escape de HTML obrigatório.
Autoria: AnswrSe3kr
"""
import html as html_lib
from datetime import datetime
from pathlib import Path


# 🔧 Helpers (escape) e geração do HTML
def _esc(s: str) -> str:
    """Escape HTML para exibição segura."""
    return html_lib.escape(str(s))


def generate_domain_report(
    output_path: Path,
    by_domain: dict[str, list[str]],
    source_filename: str,
    file_hash: str,
) -> None:
    """
    Gera domain_report.html com análise por domínio (opcional).
    Design Apple-like, CSS inline. Gerado automaticamente quando há domínios.
    """
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    domain_stats = sorted(
        [(d, len(emails)) for d, emails in by_domain.items()],
        key=lambda x: -x[1],
    )

    css = """
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Helvetica Neue', sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      min-height: 100vh; padding: 40px 20px; color: #1d1d1f; }
    .container { max-width: 1200px; margin: 0 auto; }
    .card { background: rgba(255,255,255,0.85); backdrop-filter: blur(20px);
      border-radius: 24px; padding: 40px; margin-bottom: 32px;
      box-shadow: 0 4px 6px rgba(0,0,0,0.07); }
    h1 { font-size: 2em; margin-bottom: 16px; }
    h2 { font-size: 1.5em; margin: 24px 0 16px 0; }
    table { width: 100%; border-collapse: collapse; margin: 16px 0;
      border-radius: 12px; overflow: hidden; }
    th { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white; padding: 14px 20px; text-align: left; font-weight: 600; }
    td { padding: 12px 20px; border-bottom: 1px solid rgba(0,0,0,0.06); }
    tr:hover { background: rgba(102, 126, 234, 0.05); }
    .footer { text-align: center; padding: 24px; color: #86868b; font-size: 0.9em; }
    .hash { font-family: 'SF Mono', Monaco, monospace; background: rgba(0,0,0,0.04);
      padding: 6px 10px; border-radius: 8px; word-break: break-all; font-size: 0.85em; }
    """

    head = (
        "<head><meta charset=\"UTF-8\"><meta name=\"viewport\" "
        "content=\"width=device-width, initial-scale=1.0\">"
        "<title>Email Extractor - Análise de Domínios</title><style>"
        + css + "</style></head>"
    )
    card_style = (
        "background: linear-gradient(135deg, rgba(102,126,234,0.95) 0%, "
        "rgba(118,75,162,0.95) 100%); color: white; border: none;"
    )
    hash_style = "margin-top:12px;color:rgba(255,255,255,0.9);"
    table_head = (
        '<div class="card"><h2>Domínios por quantidade</h2><table><thead><tr>'
        '<th>Domínio</th><th>Qtd e-mails</th></tr></thead><tbody>'
    )
    parts = [
        "<!DOCTYPE html>",
        '<html lang="pt-BR">',
        head,
        "<body><div class=\"container\">",
        f'<div class="card" style="{card_style}">',
        "<h1 style=\"color: white;\">🌐 Relatório de Análise de Domínios</h1>",
        f"<p><strong>📄</strong> {_esc(source_filename)}</p>",
        f"<p><strong>🕐</strong> {_esc(ts)}</p>",
        f"<p class=\"hash\" style=\"{hash_style}\"><strong>🔐</strong> {_esc(file_hash)}</p>",
        "</div>",
        table_head,
    ]
    for domain, count in domain_stats:
        parts.append(f"<tr><td>{_esc(domain)}</td><td>{count}</td></tr>")
    parts.append("</tbody></table></div>")
    parts.append('<div class="footer">')
    parts.append(f"<p>Projeto: Email Extractor from TXT | Timestamp: {_esc(ts)}</p>")
    parts.append(f"<p class=\"hash\">Hash SHA-256: {_esc(file_hash)}</p>")
    parts.append("</div></div></body></html>")

    try:
        output_path.write_text("\n".join(parts), encoding="utf-8")
    except OSError:
        pass
