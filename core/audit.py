"""
📋 Logging estruturado e cadeia de custódia forense.
Registro de eventos com timestamps ISO.
Autoria: AnswrSe3kr
"""
import json
import os
import platform
import socket
from datetime import datetime
from pathlib import Path
from typing import Any

from ..config import VERSION


# ⏱️ Timestamps
def _timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _timestamp_iso() -> str:
    return datetime.now().isoformat()


# 📝 Log em texto (legado)
def log_message(
    log_path: Path,
    level: str,
    message: str,
) -> None:
    """Escreve uma linha no log.txt."""
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"{_timestamp()} - {level} - {message}\n")
    except OSError:
        pass


# 🔐 Cadeia de custódia (texto legado)
def write_chain_header(
    chain_path: Path,
    start_time: str,
    file_processed: str,
    file_hash: str,
) -> None:
    """Escreve cabeçalho da cadeia de custódia (timestamp ISO, arquivo, hash)."""
    try:
        with open(chain_path, "w", encoding="utf-8") as f:
            f.write("=" * 80 + "\n")
            f.write("CADEIA DE CUSTÓDIA - Email Extractor from TXT\n")
            f.write("=" * 80 + "\n")
            f.write(f"Data/Hora de Início: {start_time}\n")
            f.write(f"Arquivo Processado: {file_processed}\n")
            f.write(f"Hash SHA-256 do Arquivo: {file_hash}\n")
            f.write("=" * 80 + "\n\n")
    except OSError:
        pass


def append_chain_inicio_metadata(chain_path: Path) -> None:
    """Registra evento INÍCIO com metadados do ambiente (hostname, usuário, OS, python, versão)."""
    try:
        meta = {
            "hostname": socket.gethostname(),
            "usuario": os.environ.get("USER", os.environ.get("USERNAME", "—")),
            "sistema_operacional": platform.system(),
            "python_version": platform.python_version(),
            "versao_aplicativo": VERSION,
        }
        desc = "; ".join(f"{k}={v}" for k, v in meta.items())
        with open(chain_path, "a", encoding="utf-8") as f:
            f.write(f"[{_timestamp_iso()}] INÍCIO (metadados ambiente): {desc}\n")
    except OSError:
        pass


def append_chain_event(chain_path: Path, event: str, description: str) -> None:
    """Append evento na cadeia de custódia."""
    try:
        with open(chain_path, "a", encoding="utf-8") as f:
            f.write(f"[{_timestamp()}] {event}: {description}\n")
    except OSError:
        pass


def append_chain_metadata(
    chain_path: Path,
    file_hash: str,
    output_hashes: dict[str, str],
) -> None:
    """Append metadados JSON no final da cadeia."""
    try:
        meta = {
            "hostname": socket.gethostname(),
            "usuario": os.environ.get("USER", os.environ.get("USERNAME", "—")),
            "sistema_operacional": platform.system(),
            "python_version": platform.python_version(),
            "versao_aplicativo": VERSION,
            "hashes_outputs": output_hashes,
        }
        with open(chain_path, "a", encoding="utf-8") as f:
            f.write("\n")
            f.write(json.dumps(meta, indent=2, ensure_ascii=False))
            f.write("\n")
    except OSError:
        pass


# 📄 Saída em JSON (logs.json e custody.json)

# Níveis de log suportados (para resumo e validação)
LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


def append_log_entry(
    entries: list[dict],
    level: str,
    message: str,
    step: str | None = None,
    extra: dict[str, Any] | None = None,
) -> None:
    """
    Adiciona uma entrada ao buffer de log.
    level: DEBUG, INFO, WARNING, ERROR.
    step: fase do pipeline (ex.: hash, extract, validate).
    extra: dados estruturados opcionais (ex.: encoding, contagem).
    """
    entry: dict[str, Any] = {
        "timestamp": _timestamp(),
        "timestamp_iso": _timestamp_iso(),
        "level": level.upper() if level else "INFO",
        "message": message,
    }
    if step:
        entry["step"] = step
    if extra:
        entry["extra"] = extra
    entries.append(entry)


# 📊 Resumo por nível
def _log_resumo(entries: list[dict]) -> dict[str, int]:
    """Conta entradas por nível para o resumo."""
    resumo: dict[str, int] = {k: 0 for k in LOG_LEVELS}
    for e in entries:
        lvl = e.get("level", "INFO")
        if lvl in resumo:
            resumo[lvl] += 1
        else:
            resumo["INFO"] = resumo.get("INFO", 0) + 1
    return resumo


# 📋 Escrita logs.json
def write_logs_json(
    path: Path,
    entries: list[dict],
    session_id: str | None = None,
) -> None:
    """
    Escreve logs.json com estrutura enriquecida:
    sessao, inicio, entradas (array), resumo (contagem por nível).
    """
    try:
        inicio = (
            _timestamp_iso()
            if not entries
            else entries[0].get("timestamp_iso", _timestamp_iso())
        )
        payload: dict[str, Any] = {
            "versao_estrutura": 1,
            "sessao": session_id,
            "inicio": inicio,
            "entradas": entries,
            "resumo": _log_resumo(entries),
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
    except OSError as e:
        from .exceptions import OutputIOError
        raise OutputIOError(f"Erro ao escrever logs.json: {e}") from e


# 🔐 Metadados e custody.json
def build_custody_metadata(
    output_hashes: dict[str, str],
    session_id: str | None = None,
) -> dict:
    """Metadados para custody.json (ambiente, hashes, id da sessão)."""
    meta: dict[str, Any] = {
        "hostname": socket.gethostname(),
        "usuario": os.environ.get("USER", os.environ.get("USERNAME", "—")),
        "sistema_operacional": platform.system(),
        "python_version": platform.python_version(),
        "versao_aplicativo": VERSION,
        "timestamp_geracao": _timestamp_iso(),
        "hashes_outputs": output_hashes,
    }
    if session_id:
        meta["id_sessao"] = session_id
    return meta


def write_custody_json(
    path: Path,
    start_time: str,
    file_processed: str,
    file_hash: str,
    events: list[dict],
    metadata: dict,
    session_id: str | None = None,
    end_time: str | None = None,
) -> None:
    """
    Escreve custody.json: cabeçalho (com id_sessao, data_hora_fim),
    eventos com ordem sequencial (ordem 1-based), metadados.
    Cada evento pode ter: timestamp, evento, descricao, detalhes (opcional).
    """
    try:
        end = end_time or _timestamp()
        cabecalho: dict[str, Any] = {
            "data_hora_inicio": start_time,
            "data_hora_fim": end,
            "arquivo_processado": file_processed,
            "hash_sha256_arquivo": file_hash,
        }
        if session_id:
            cabecalho["id_sessao"] = session_id

        eventos_com_ordem: list[dict] = []
        for i, ev in enumerate(events, start=1):
            copia: dict[str, Any] = {
                "ordem": i,
                "timestamp": ev.get("timestamp", _timestamp()),
                "timestamp_iso": ev.get("timestamp_iso", _timestamp_iso()),
                "evento": ev.get("evento", ""),
                "descricao": ev.get("descricao", ""),
            }
            if ev.get("detalhes") is not None:
                copia["detalhes"] = ev["detalhes"]
            eventos_com_ordem.append(copia)

        data: dict[str, Any] = {
            "versao_estrutura": 1,
            "cabecalho": cabecalho,
            "eventos": eventos_com_ordem,
            "metadados": metadata,
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError as e:
        from .exceptions import OutputIOError
        raise OutputIOError(f"Erro ao escrever custody.json: {e}") from e
