"""
🖥️ CLI com Rich: banner, validação de argumentos, barra de progresso, cards finais.
Nunca executa lógica pesada; usa Emoji Registry obrigatoriamente.
Autoria: AnswrSe3kr
"""
import argparse
import os
import sys
from pathlib import Path

from rich.console import Console
from rich.progress import BarColumn, Progress, TaskProgressColumn, TextColumn

from .config import OUTPUT_DIR, VERSION
from .core.exceptions import (
    EmailExtractorError,
    EncodingError,
    InputFileNotFoundError,
    InvalidFileError,
    OutputIOError,
)
from .pipeline import format_size, run
from .ui.emoji import E
from .ui.messages import (
    banner as ui_banner,
)
from .ui.messages import (
    error_card,
    executive_summary_card,
    files_generated_card,
    hash_card,
    info_block,
    stats_card,
    step_message,
    success_footer,
    top_domains_card,
)

console = Console()


def _ensure_output_dir() -> None:
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="email_extractor",
        description=(
            "Extrai, valida e analisa e-mails a partir de arquivos .txt, "
            "gerando relatórios e outputs auditáveis."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  python main.py dados.txt
  python main.py dados_grandes.txt --streaming
        """.strip(),
    )
    parser.add_argument(
        "arquivo",
        type=str,
        help="Caminho para o arquivo .txt",
    )
    parser.add_argument(
        "--streaming",
        action="store_true",
        help="Processamento linha a linha (recomendado para arquivos grandes)",
    )
    args = parser.parse_args()

    # ✅ Validar argumentos (existência, tipo, extensão, permissão)
    input_path = Path(args.arquivo)
    if not input_path.exists():
        error_card(
            "Arquivo não encontrado",
            "O arquivo não existe no caminho informado.",
            "Verifique o caminho e se o nome do arquivo está correto.",
        )
        sys.exit(1)
    if not input_path.is_file():
        error_card(
            "Entrada inválida",
            "O caminho informado não é um arquivo (pode ser uma pasta).",
            "Informe o caminho de um arquivo .txt.",
        )
        sys.exit(1)
    if input_path.suffix.lower() != ".txt":
        error_card(
            "Formato não aceito",
            "Este programa aceita apenas arquivos com extensão .txt.",
            "Use um arquivo salvo como .txt e tente novamente.",
        )
        sys.exit(1)
    if not os.access(input_path.resolve(), os.R_OK):
        error_card(
            "Permissão negada",
            "Não é possível ler o arquivo (falta de permissão).",
            "Ajuste as permissões do arquivo ou use um usuário com acesso de leitura.",
        )
        sys.exit(1)

    try:
        _ensure_output_dir()
    except OSError:
        error_card(
            "Erro ao criar pasta de saída",
            "Não foi possível criar a pasta onde os resultados serão salvos.",
            "Verifique permissões do diretório ou altere o diretório de saída na configuração.",
        )
        sys.exit(1)
    input_abs = input_path.resolve()

    # 📢 Banner e informações iniciais
    ui_banner(VERSION)
    try:
        from .core.io import detect_encoding
        encoding = detect_encoding(input_abs)
    except Exception:
        encoding = "utf-8"
    size_formatted = format_size(input_abs.stat().st_size)
    output_preview = str(Path(OUTPUT_DIR).resolve())
    info_block(str(input_abs), size_formatted, encoding, output_preview)

    # 📊 Barra de progresso: 6 etapas (hash, extract, validate, domains, analysis, report)
    PROGRESS_TOTAL = 6

    def on_step(key: str, msg: str) -> None:
        step_message(key, msg)
        if progress_ref["progress"] is not None and progress_ref["task_id"] is not None:
            p = progress_ref["progress"]
            tid = progress_ref["task_id"]
            p.update(tid, advance=1)

    progress_ref: dict = {"progress": None, "task_id": None}

    try:
        with Progress(
            TextColumn(f"{E.get('progress')} [bold blue]{{task.description}}"),
            BarColumn(bar_width=30, style="blue", complete_style="green"),
            TaskProgressColumn(),
            console=console,
        ) as progress:
            progress_ref["progress"] = progress
            task_id = progress.add_task("Processando…", total=PROGRESS_TOTAL)
            progress_ref["task_id"] = task_id
            result = run(input_abs, streaming=args.streaming, on_step=on_step)
            progress.update(task_id, completed=PROGRESS_TOTAL)

        analysis = result["analysis"]
        session_dir = result["session_dir"]
        file_hash = result["file_hash"]

        # 📊 Cards de resultado
        stats_card(
            analysis["total_occurrences"],
            analysis["unique_emails"],
            analysis["unique_domains"],
        )
        top_5 = analysis.get("top_10_domains", [])[:5]
        top_domains_card(top_5, max_n=5)

        files_generated = [
            (str(result["emails_file"]), result["emails_file"].exists()),
            (str(result["report_path"]), result["report_path"].exists()),
            (str(result["logs_json_path"]), result["logs_json_path"].exists()),
            (str(result["custody_path"]), result["custody_path"].exists()),
        ]
        files_generated_card(files_generated)
        hash_card(file_hash)

        # 📋 Resumo executivo ao final da consulta
        top1 = top_5[0] if top_5 else None
        executive_summary_card(
            file_processed=input_path.name,
            total_occurrences=analysis["total_occurrences"],
            unique_emails=analysis["unique_emails"],
            unique_domains=analysis["unique_domains"],
            output_path=str(session_dir),
            file_hash=file_hash,
            top_domain=top1,
        )
        success_footer(str(session_dir))

    # ❌ Tratamento de exceções (cards de erro amigáveis + exit 1)
    except InputFileNotFoundError as e:
        error_card(
            "Arquivo não encontrado",
            str(e) if str(e) else "O arquivo informado não existe.",
            "Verifique o caminho e se o arquivo existe.",
        )
        sys.exit(1)
    except InvalidFileError as e:
        error_card(
            "Arquivo inválido",
            str(e) if str(e) else "O arquivo não é válido para processamento.",
            "Informe o caminho de um arquivo .txt existente.",
        )
        sys.exit(1)
    except EncodingError:
        error_card(
            "Problema ao ler o arquivo",
            "Não foi possível ler o arquivo (problema de codificação do texto).",
            "Tente salvar o arquivo em UTF-8 no seu editor e execute novamente.",
        )
        sys.exit(1)
    except OutputIOError:
        error_card(
            "Erro ao salvar resultados",
            "Não foi possível gravar os arquivos de saída (relatório, lista de e-mails, etc.).",
            "Verifique permissão de escrita na pasta de saída. Detalhes em logs.json.",
        )
        sys.exit(1)
    except EmailExtractorError as e:
        msg = str(e) if str(e) else "Ocorreu um erro durante o processamento."
        error_card("Erro", msg, "Verifique o arquivo de entrada e tente novamente.")
        sys.exit(1)
    except Exception:
        error_card(
            "Erro inesperado",
            "Ocorreu um erro inesperado durante a execução.",
            "Consulte o arquivo logs.json na pasta de saída (se existir) para mais detalhes.",
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
