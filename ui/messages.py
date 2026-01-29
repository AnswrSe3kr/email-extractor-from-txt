"""
🖼️ Componentes Rich: cards de sucesso, erro, avisos, progresso.
Visual Apple-like: painéis arredondados, padding generoso, emojis em todas as mensagens.
Usa sempre Emoji Registry (E). Autoria: AnswrSe3kr
"""
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .emoji import E

console = Console()

# 🍎 Estilo Apple-like: bordas arredondadas, padding consistente
_PANEL_PADDING = (1, 2)
_PANEL_BOX = box.ROUNDED


# 🚀 Banner e informações iniciais
def banner(version: str) -> None:
    """Banner inicial: nome do projeto + versão (com emoji)."""
    title = f"{E.get('start')} Email Extractor from TXT v{version}"
    console.print(Panel(
        title,
        style="bold blue",
        border_style="blue",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def info_block(
    file_path: str,
    size_formatted: str,
    encoding: str,
    output_dir: str,
) -> None:
    """Bloco com informações iniciais (emojis em cada linha)."""
    table = Table.grid(padding=(0, 2))
    table.add_row(f"{E.get('file')} Arquivo:", file_path)
    table.add_row(f"{E.get('size')} Tamanho:", size_formatted)
    table.add_row(f"{E.get('encoding')} Encoding:", encoding)
    table.add_row(f"{E.get('folder')} Saída:", output_dir)
    console.print(Panel(
        table,
        title=f"{E.get('info')} Informações",
        border_style="bright_black",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


# ⏳ Etapas do pipeline
def step_message(step_key: str, message: str) -> None:
    """Mensagem de etapa (extraindo, validando, etc.)."""
    emoji = E.get(step_key)
    console.print(f"  {emoji} {message}")


# ✅ Cards de resultado (sucesso, erro, aviso) — todos com emoji no título
def success_card(title: str, content: str | Table) -> None:
    """Card de sucesso (verde, emoji no título)."""
    console.print(Panel(
        content,
        title=f"{E.get('ok')} {title}",
        border_style="green",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def error_card(title: str, message: str, hint: str = "") -> None:
    """Card de erro (vermelho, emoji no título)."""
    body = message
    if hint:
        body += f"\n\n{hint}"
    console.print(Panel(
        body,
        title=f"{E.get('fail')} {title}",
        border_style="red",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def warning_message(message: str) -> None:
    """Aviso (amarelo, com emoji)."""
    console.print(f"  {E.get('warn')} {message}")


# 📊 Cards de estatísticas e resumo (todos com emoji no título e nas linhas)
def stats_card(
    total_occurrences: int,
    unique_emails: int,
    unique_domains: int,
) -> None:
    """Card com estatísticas gerais (emoji no título)."""
    table = Table.grid(padding=(0, 2))
    table.add_row("Total de ocorrências:", str(total_occurrences))
    table.add_row("E-mails únicos:", str(unique_emails))
    table.add_row("Domínios únicos:", str(unique_domains))
    console.print(Panel(
        table,
        title=f"{E.get('stats')} Estatísticas",
        border_style="green",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def top_domains_card(domains: list[tuple[str, int]], max_n: int = 5) -> None:
    """Card Top N domínios com medalhas (emoji no título e nas linhas)."""
    medals = [E.get("gold"), E.get("silver"), E.get("bronze"), "  ", "  "]
    table = Table(show_header=True, header_style="bold")
    table.add_column("#", width=3)
    table.add_column("Domínio")
    table.add_column("Qtd", justify="right")
    for i, (domain, count) in enumerate(domains[:max_n]):
        medal = medals[i] if i < len(medals) else "  "
        table.add_row(medal, domain, str(count))
    console.print(Panel(
        table,
        title=f"{E.get('stats')} Top {max_n} domínios",
        border_style="blue",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def files_generated_card(files: list[tuple[str, bool]]) -> None:
    """Card listando arquivos gerados e status (emoji no título e na coluna Status)."""
    table = Table(show_header=True, header_style="bold")
    table.add_column("Arquivo")
    table.add_column("Status")
    for path, ok in files:
        status = f"{E.get('ok')} OK" if ok else f"{E.get('fail')} Falha"
        table.add_row(path, status)
    console.print(Panel(
        table,
        title=f"{E.get('folder')} Arquivos gerados",
        border_style="bright_black",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def hash_card(file_hash: str) -> None:
    """Card com hash SHA-256 do arquivo original (emoji no título)."""
    title = f"{E.get('hash')} Hash SHA-256 do arquivo original"
    console.print(Panel(
        file_hash,
        title=title,
        border_style="bright_black",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()


def success_footer(output_path: str) -> None:
    """Mensagem final de sucesso com emoji e caminho da pasta."""
    console.print(f"  {E.get('ok')} Concluído. Saída em: [bold]{output_path}[/bold]")
    console.print()


# 📋 Resumo executivo (final da consulta) — emojis em todas as linhas
def executive_summary_card(
    file_processed: str,
    total_occurrences: int,
    unique_emails: int,
    unique_domains: int,
    output_path: str,
    file_hash: str,
    top_domain: tuple[str, int] | None = None,
) -> None:
    """Card de resumo executivo (emoji em cada linha)."""
    table = Table.grid(padding=(0, 2))
    table.add_row(f"{E.get('file')} Arquivo processado:", file_processed)
    table.add_row(f"{E.get('stats')} Ocorrências totais:", str(total_occurrences))
    table.add_row(f"{E.get('extract')} E-mails únicos:", str(unique_emails))
    table.add_row(f"{E.get('domains')} Domínios únicos:", str(unique_domains))
    if top_domain:
        dom, count = top_domain
        table.add_row(f"{E.get('gold')} Top domínio:", f"{dom} ({count} e-mails)")
    table.add_row(f"{E.get('folder')} Pasta de saída:", output_path)
    table.add_row(f"{E.get('hash')} Hash SHA-256:", file_hash)
    console.print(Panel(
        table,
        title=f"{E.get('stats')} Resumo executivo",
        border_style="green",
        padding=_PANEL_PADDING,
        box=_PANEL_BOX,
    ))
    console.print()
