# Fluxo de funcionamento

Descrição do fluxo de execução do Email Extractor from TXT, da entrada na CLI até a geração dos outputs.

**Autoria:** AnswrSe3kr

---

## Visão geral

```
Usuário → CLI (argumentos, validação) → Pipeline → Core (io, extractor, validators, analysis, audit)
                                                          → Report (HTML)
                                                          → Saída (emails.txt, logs.json, custody.json)
```

O CLI **não** executa lógica de negócio: apenas valida argumentos, exibe informações e chama o pipeline. Todo o processamento é feito no **pipeline** e nos módulos do **core**.

---

## 1. Entrada (CLI)

1. Usuário executa: `python main.py arquivo.txt [--streaming]`
2. **Argumentos:** caminho do arquivo (obrigatório) e flag `--streaming` (opcional).
3. **Validações na CLI (antes do pipeline):**
   - Arquivo existe
   - É um arquivo regular (não é diretório)
   - Extensão `.txt`
   - Permissão de leitura
4. Criação da pasta de saída (`output/`) se não existir.
5. Exibição do banner (Rich), bloco de informações (arquivo, tamanho, encoding, pasta de saída).

---

## 2. Pipeline — Orquestração

O `pipeline.run()` executa as etapas em ordem fixa.

### 2.1 Inicialização

- Verificação de existência do arquivo (raise `InputFileNotFoundError` se falhar).
- Limpeza de cache de e-mail e rejection_reasons (validators).
- Criação da pasta da sessão: `output/{nome-arquivo}-{YYYYMMDD-HHMMSS}/`.
- Inicialização de buffers: `log_entries`, `custody_events`.

### 2.2 Hash do arquivo original

- Cálculo do SHA-256 do arquivo de entrada.
- Registro em log e evento de custódia (INÍCIO com encoding).

### 2.3 Detecção de encoding e tamanho

- `detect_encoding(path)` — chardet; fallback UTF-8.
- Tamanho do arquivo para exibição.

### 2.4 Leitura

- **Modo normal:** `read_file(path, encoding)` — arquivo lido por completo; retorna lista de linhas com conteúdo.
- **Modo streaming:** `read_file_streaming(path, encoding)` — gerador linha a linha; resultado convertido em lista para o restante do pipeline.
- Se nenhuma linha com conteúdo: registro de WARNING no log.
- Evento de custódia: LEITURA (quantidade de linhas, modo streaming).

### 2.5 Extração

- `extract_and_count(lines)` — regex RFC-like, suporte a `mailto:`, normalização de prefixos `email=`, `e-mail=`, `mail=` (ex.: `email=nf@...` → `nf@...`).
- Retorno: dicionário de candidatos a e-mail → contagem; referências de linha.
- Evento de custódia: EXTRAÇÃO (quantidade de candidatos).

### 2.6 Validação

- **E-mails:** para cada candidato, `validate_email_cached(candidato)` — regex avançado (sem DNS). Mantidos apenas os válidos e normalizados.
- **Domínios:** para cada e-mail válido, `get_domain(email)` e `validate_domain_cached(domain)` — validação **apenas estrutural** (labels + TLD 2–24 chars), sem tldextract nem cache. E-mails cujo domínio for inválido são descartados.
- Contagens finais: soma de ocorrências por e-mail normalizado válido.
- Evento de custódia: VALIDAÇÃO (quantidade de e-mails válidos).

### 2.7 Análise

- `analyze_emails(final_counts, valid_emails)` — padrões de prefixo, classificação (corporate, personal, temporary, disposable, suspicious), estatísticas, top domínios/prefixos, agrupamento por departamento (`by_department`, `department_counts`), e-mails de contato genérico (`generic_contact_emails`: contato@, info@) com recomendação de setores específicos.
- Evento de custódia: ANÁLISE (domínios únicos, total de ocorrências).

### 2.8 Geração de outputs

1. **emails.txt** — lista ordenada de e-mails válidos, um por linha, UTF-8. Em falha de escrita: log ERROR, raise `OutputIOError`.
2. **report.html** — relatório HTML (design Apple-like) com análise, tabelas, filtros, e-mails por domínio, classificação, card **Departamentos identificados** (por setor), recomendação para contato genérico (contato@/info@), prefixos genéricos de risco. Em falha: log ERROR, raise `OutputIOError`.
3. **logs.json** — log estruturado (sessão, entradas com timestamp/step/extra, resumo por nível). Escrito com `session_id`.
4. **custody.json** — cadeia de custódia: cabeçalho (início, fim, arquivo, hash), eventos com ordem e detalhes, metadados (ambiente, hashes dos outputs). Hashes dos arquivos gerados calculados antes de escrever custody.json; hash de custody.json incluído nos metadados quando aplicável.
5. **Atualização final de logs.json** — entrada "Processamento finalizado com sucesso"; reescrita do arquivo com sessão e resumo atualizados.

### 2.9 Retorno

O pipeline retorna um dicionário com: `session_dir`, `file_hash`, `analysis`, `output_hashes`, `encoding`, `size_formatted`, `input_path`, `emails_file`, `report_path`, `logs_json_path`, `custody_path`.

---

## 3. Saída na CLI (sucesso)

- Barra de progresso (6 etapas) durante o processamento.
- Cards Rich: estatísticas (ocorrências, e-mails únicos, domínios), top 5 domínios, arquivos gerados (caminhos e existência), hash do arquivo original.
- **Resumo executivo** — card único ao final com arquivo processado, totais, top domínio, pasta de saída e hash SHA-256.
- Mensagem de conclusão com caminho da pasta de sessão.

---

## 4. Em caso de erro

- Exceções lançadas pelo pipeline ou pela criação da pasta de saída são capturadas pela CLI.
- Para cada tipo de exceção, um card de erro (Rich) é exibido com título, mensagem e sugestão.
- `sys.exit(1)` em qualquer erro. Ver documento **TRATAMENTOS_DE_ERROS.md**.

---

## Diagrama resumido

```
[CLI: validação de argumentos]
         ↓
[Pipeline: criar sessão, hash, encoding]
         ↓
[Leitura: read_file ou read_file_streaming]
         ↓
[Extração: extract_and_count]
         ↓
[Validação: e-mails + domínios]
         ↓
[Análise: analyze_emails]
         ↓
[Outputs: emails.txt, report.html, logs.json, custody.json]
         ↓
[CLI: cards de resumo, success_footer]
```

Cada etapa relevante gera entradas de log e eventos de custódia para rastreabilidade e auditoria.
