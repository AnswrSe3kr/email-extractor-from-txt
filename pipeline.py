"""
🔄 Orquestrador central: leitura, extração, validação, análise, outputs, auditoria.
Fluxo determinístico e auditável.
Autoria: AnswrSe3kr
"""
from datetime import datetime
from pathlib import Path
from typing import Any

from .config import OUTPUT_DIR
from .core.analysis import analyze_emails
from .core.audit import (
    _timestamp,
    _timestamp_iso,
    append_log_entry,
    build_custody_metadata,
    write_custody_json,
    write_logs_json,
)
from .core.exceptions import InputFileNotFoundError, OutputIOError
from .core.extractor import extract_and_count
from .core.hashing import sha256_file
from .core.io import detect_encoding, read_file, read_file_streaming
from .core.sanitization import sanitize_filename
from .core.validators import (
    clear_caches,
    get_domain,
    validate_domain_cached,
    validate_email_cached,
)
from .report.html import generate_report


# 📏 Utilitários
def format_size(size_bytes: int) -> str:
    """Formata tamanho em bytes para KB, MB, GB."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    if size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"


def run(
    input_path: str | Path,
    streaming: bool = False,
    on_step: callable = None,
) -> dict[str, Any]:
    """
    Executa pipeline completo. Retorna dicionário com:
    - session_dir, file_hash, analysis, output_hashes, encoding, size_formatted, etc.
    """
    input_path = Path(input_path).resolve()
    if not input_path.exists() or not input_path.is_file():
        raise InputFileNotFoundError(f"Arquivo não encontrado: {input_path}")

    clear_caches()
    # 📁 Criar pasta da sessão
    now = datetime.now()
    timestamp = now.strftime("%Y%m%d-%H%M%S")
    safe_name = sanitize_filename(input_path.name, max_length=100)
    session_name = f"{safe_name}-{timestamp}"
    session_dir = Path(OUTPUT_DIR) / session_name
    session_dir.mkdir(parents=True, exist_ok=True)

    log_entries: list[dict] = []
    custody_events: list[dict] = []
    start_time = now.strftime("%Y-%m-%d %H:%M:%S")

    def step(key: str, msg: str, extra: dict | None = None):
        if on_step:
            on_step(key, msg)
        append_log_entry(log_entries, "INFO", msg, step=key, extra=extra)

    def custody_event(event: str, description: str, detalhes: dict | None = None):
        custody_events.append({
            "timestamp": _timestamp(),
            "timestamp_iso": _timestamp_iso(),
            "evento": event,
            "descricao": description,
            **({"detalhes": detalhes} if detalhes is not None else {}),
        })

    # 🔐 Hash do arquivo original
    file_hash = sha256_file(input_path)
    step("hash", "Hash SHA-256 do arquivo calculado")

    # 🔤 Encoding e tamanho
    encoding = detect_encoding(input_path)
    size_bytes = input_path.stat().st_size
    size_formatted = format_size(size_bytes)

    # Inicialização forense: evento INÍCIO
    custody_event(
        "INÍCIO", f"Processamento iniciado. Encoding: {encoding}", {"encoding": encoding}
    )
    append_log_entry(
        log_entries, "INFO", f"Início do processamento: {input_path}",
        extra={"arquivo": str(input_path)},
    )
    append_log_entry(
        log_entries, "INFO", f"Encoding detectado: {encoding}",
        extra={"encoding": encoding},
    )

    # 📧 Leitura e extração
    step("extract", "Extraindo e-mails")
    if streaming:
        lines = list(read_file_streaming(input_path, encoding))
    else:
        lines = read_file(input_path, encoding)
    if not lines:
        append_log_entry(
            log_entries, "WARNING", "Nenhuma linha com conteúdo encontrada",
            step="extract",
        )
    custody_event(
        "LEITURA", f"{len(lines)} linhas lidas",
        {"linhas": len(lines), "streaming": streaming},
    )

    # 📤 Extração de candidatos
    email_counts, line_refs = extract_and_count(lines)
    custody_event(
        "EXTRAÇÃO", f"{len(email_counts)} candidatos extraídos",
        {"candidatos": len(email_counts)},
    )

    # 🧪 Validação e-mails + domínios
    step("validate", "Validando e-mails")
    valid_emails: set[str] = set()
    for cand, _ in email_counts.items():
        ok, norm = validate_email_cached(cand)
        if ok and norm:
            valid_emails.add(norm)
    step("domains", "Validando domínios")
    for email in list(valid_emails):
        domain = get_domain(email)
        if domain:
            ok, reason = validate_domain_cached(domain)
            if not ok:
                valid_emails.discard(email)
    custody_event(
        "VALIDAÇÃO", f"{len(valid_emails)} e-mails válidos",
        {"emails_validos": len(valid_emails)},
    )

    # 📊 Contagens finais: soma por e-mail normalizado válido
    final_counts: dict[str, int] = {}
    for cand, count in email_counts.items():
        ok, norm = validate_email_cached(cand)
        if norm and norm in valid_emails:
            final_counts[norm] = final_counts.get(norm, 0) + count
    for e in valid_emails:
        if e not in final_counts:
            final_counts[e] = 1

    # 🧠 Análise
    step("analysis", "Analisando padrões")
    analysis = analyze_emails(final_counts, valid_emails)
    custody_event(
        "ANÁLISE", "Padrões e classificação concluídos",
        {
            "dominios_unicos": analysis.get("unique_domains", 0),
            "total_ocorrencias": analysis.get("total_occurrences", 0),
        },
    )

    # 📄 Geração dos outputs na pasta da consulta (output/nome-YYYYMMDD-HHMMSS/)
    # 1) emails.txt — lista simples, um e-mail por linha, UTF-8
    emails_file = session_dir / "emails.txt"
    try:
        sorted_emails = sorted(valid_emails)
        emails_file.write_text("\n".join(sorted_emails) + "\n", encoding="utf-8")
    except OSError as e:
        append_log_entry(
            log_entries, "ERROR", f"Erro ao escrever emails.txt: {e}",
            step="output", extra={"arquivo": "emails.txt"},
        )
        raise OutputIOError(f"Erro ao escrever emails.txt: {e}") from e
    step("report", "Gerando relatório")
    custody_event("OUTPUT_GERADO", "emails.txt")

    # 2) report.html — HTML Apple-like 📊
    report_path = session_dir / "report.html"
    try:
        generate_report(
            report_path,
            analysis,
            input_path.name,
            file_hash,
        )
    except (OSError, OutputIOError) as e:
        append_log_entry(
            log_entries, "ERROR", f"Erro ao escrever report.html: {e}",
            step="output", extra={"arquivo": "report.html"},
        )
        if not isinstance(e, OutputIOError):
            raise OutputIOError(f"Erro ao escrever report.html: {e}") from e
        raise
    custody_event("OUTPUT_GERADO", "report.html")

    # 3) logs.json — log estruturado 📋
    append_log_entry(log_entries, "INFO", "Log finalizado", step="output")
    logs_json_path = session_dir / "logs.json"
    write_logs_json(logs_json_path, log_entries, session_id=session_name)
    custody_event("OUTPUT_GERADO", "logs.json")

    # 4) custody.json — cadeia de custódia forense 🔐
    output_hashes: dict[str, str] = {}
    for name, p in [
        ("report.html", report_path),
        ("emails.txt", emails_file),
        ("logs.json", logs_json_path),
    ]:
        if p.exists():
            output_hashes[name] = sha256_file(p)
    custody_event(
        "HASH_OUTPUTS", "Hashes calculados",
        {"arquivos": list(output_hashes.keys())},
    )
    custody_event("FIM", "Processamento finalizado")
    end_time = _timestamp()
    metadata = build_custody_metadata(output_hashes, session_id=session_name)
    custody_path = session_dir / "custody.json"
    write_custody_json(
        custody_path,
        start_time,
        str(input_path),
        file_hash,
        custody_events,
        metadata,
        session_id=session_name,
        end_time=end_time,
    )
    if custody_path.exists():
        output_hashes["custody.json"] = sha256_file(custody_path)
    append_log_entry(log_entries, "INFO", "Processamento finalizado com sucesso", step="fim")
    write_logs_json(logs_json_path, log_entries, session_id=session_name)

    return {
        "session_dir": session_dir,
        "file_hash": file_hash,
        "analysis": analysis,
        "output_hashes": output_hashes,
        "encoding": encoding,
        "size_formatted": size_formatted,
        "input_path": input_path,
        "emails_file": emails_file,
        "report_path": report_path,
        "logs_json_path": logs_json_path,
        "custody_path": custody_path,
    }
