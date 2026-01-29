# API — Email Extractor from TXT

Documentação dos módulos e funções públicas do projeto. Validação de domínio: apenas estrutural (labels + TLD 2–24 chars), sem tldextract nem cache.

**Autoria:** AnswrSe3kr

---

## Pontos de entrada

- **`email_extractor.cli.main()`** — CLI Rich; uso: `python main.py arquivo.txt [--streaming]`.
- **`email_extractor.pipeline.run(input_path, streaming=False, on_step=None)`** — Orquestra leitura, extração, validação, análise e geração de outputs. Retorna dicionário com `session_dir`, `file_hash`, `analysis`, `output_hashes`, `emails_file`, `report_path`, `logs_json_path`, `custody_path`, etc.
- **`email_extractor.pipeline.format_size(size_bytes)`** — Formata tamanho em bytes para B, KB, MB ou GB (uso na CLI).

---

## Core

### `core.io`
- **`read_file(path, encoding=None)`** — Lê arquivo completo; retorna `list[tuple[int, str]]` (número da linha, conteúdo).
- **`read_file_streaming(path, encoding=None)`** — Gerador linha a linha para arquivos grandes.
- **`detect_encoding(path)`** — Detecta encoding (chardet); fallback UTF-8.

### `core.extractor`
- **`extract_and_count(lines)`** — Extrai candidatos a e-mail e retorna `(counts: dict[str, int], line_refs: dict[str, set[int]])`.

### `core.validators`
- **`validate_email_cached(email)`** — Retorna `(válido: bool, normalizado: str | None)`. Usa regex avançado (regex + email-validator se instalado: sintaxe + normalização, sem DNS). Fallback para só regex.
- **`validate_domain_cached(domain)`** — Retorna `(válido: bool, motivo_rejeição: str | None)`. Validação apenas estrutural (labels + TLD 2–24 chars), sem tldextract nem cache. Ver [VALIDACAO_EMAIL.md](VALIDACAO_EMAIL.md).
- **`get_domain(email)`** — Parte após `@`.
- **`BASIC_EMAIL_RE`** — Regex de sintaxe (sem dependências, rápido; não verifica existência do domínio). Ver [VALIDACAO_EMAIL.md](VALIDACAO_EMAIL.md).

### `core.analysis`
- **`analyze_emails(email_counts, valid_emails)`** — Retorna dicionário com estatísticas, padrões, classificação, top domínios/prefixos, `by_department` (e-mails agrupados por setor), `department_counts`, `generic_contact_emails` (contato@, info@ com recomendação de setores específicos).

### `core.audit` (logs e cadeia de custódia)
- **`append_log_entry(entries, level, message, step=None, extra=None)`** — Adiciona entrada ao buffer de log. Níveis: DEBUG, INFO, WARNING, ERROR. `step`: fase do pipeline; `extra`: dict opcional.
- **`write_logs_json(path, entries, session_id=None)`** — Escreve logs.json com estrutura: `versao_estrutura`, `sessao`, `inicio`, `entradas`, `resumo` (contagem por nível).
- **`build_custody_metadata(output_hashes, session_id=None)`** — Metadados para custody.json (ambiente, hashes, id_sessao, timestamp_geracao).
- **`write_custody_json(path, start_time, file_processed, file_hash, events, metadata, session_id=None, end_time=None)`** — Escreve custody.json: cabeçalho (id_sessao, data_hora_fim), eventos com `ordem` e opcional `detalhes`, metadados.
- **`_timestamp()`**, **`_timestamp_iso()`** — Timestamps para uso interno.
- **`LOG_LEVELS`** — Tuple dos níveis de log (DEBUG, INFO, WARNING, ERROR).
- *Legado (não usados pelo pipeline):* `log_message`, `write_chain_header`, `append_chain_event`, `append_chain_metadata`.

### `core.hashing`
- **`sha256_file(path)`** — Hash SHA-256 do arquivo.
- **`sha256_content(content)`** / **`sha256_string(s)`** — Hash de bytes ou string.

### `core.sanitization`
- **`sanitize_filename(name, max_length=100)`** — Nome seguro para pasta de saída.
- **`clean_string(s)`** — Limpeza básica de string.

### `core.exceptions`
- **`EmailExtractorError`** — Base.
- **`InputFileNotFoundError`**, **`InvalidFileError`**, **`EncodingError`**, **`OutputIOError`**.

---

## Report

- **`report.html.generate_report(output_path, analysis, source_filename, file_hash)`** — Gera report.html Apple-like (inclui card Departamentos identificados e recomendação para contato genérico).
- **`report.domain_html.generate_domain_report(output_path, by_domain, source_filename, file_hash)`** — Gera domain_report.html (opcional).

---

## UI

- **`ui.emoji.E`** — Emoji Registry: `E.get("ok")`, `E.fmt("file", "Texto")`.
- **`ui.messages`** — `banner()`, `info_block()`, `step_message()`, `success_card()`, `error_card()`, `stats_card()`, `top_domains_card()`, `files_generated_card()`, `hash_card()`, `executive_summary_card()`, `success_footer()`.

---

## Config

- **`config.VERSION`**, **`config.AUTHOR`**, **`config.APP_NAME`**
- **`config.OUTPUT_DIR`** — Diretório de saída (relativo ao CWD).
- **`config.MAX_FILENAME_LENGTH`**, **`config.MAX_TLD_LENGTH`**, **`config.SUPPORTED_EXTENSION`**
