# Arquitetura — Email Extractor from TXT

Visão da arquitetura modular e responsabilidades.

**Autoria:** AnswrSe3kr

---

## Princípios

- **Arquitetura modular e clara** — Separação total de responsabilidades.
- **CLI apenas orquestra e exibe** — Nenhuma lógica pesada no CLI.
- **Core concentra regras de negócio** — Extração, validação, análise, auditoria.
- **UI concentra Rich + emojis** — Emoji Registry obrigatório; sem emojis hardcoded.
- **Report concentra HTML** — report.html e domain_report.html com CSS inline Apple-like.
- **Código preparado para auditoria** — Logs, cadeia de custódia, hashes.

---

## Camadas

```
┌─────────────────────────────────────────────────────────┐
│  CLI (cli.py)                                           │
│  Banner, argumentos, barra de progresso (6 etapas),    │
│  cards finais, resumo executivo                        │
│  Usa: ui.messages, ui.emoji, pipeline.run               │
└───────────────────────────┬─────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────┐
│  Pipeline (pipeline.py)                                 │
│  Orquestra: io → extractor → validators → analysis      │
│  → report.html, emails.txt, logs.json, custody.json     │
└───────────────────────────┬─────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────┐
│  Core                                                    │
│  io, extractor, validators, analysis, audit,            │
│  hashing, sanitization, domain_analysis, exceptions     │
└─────────────────────────────────────────────────────────┘
```

---

## Fluxo de dados

1. **Entrada** — Caminho do arquivo .txt (e flag --streaming).
2. **Leitura** — `io.read_file` ou `io.read_file_streaming`; detecção de encoding.
3. **Extração** — `extractor.extract_and_count` → candidatos a e-mail.
4. **Validação** — `validators.validate_email_cached` (regex avançado) e `validate_domain_cached` (validação estrutural de domínio, sem tldextract nem cache) → e-mails válidos.
5. **Análise** — `analysis.analyze_emails` → estatísticas, padrões, classificação.
6. **Outputs** — emails.txt, report.html, logs.json, custody.json; (opcional) domain_report.html.
7. **Auditoria** — Hashes SHA-256 do arquivo original e dos outputs; eventos com timestamp.

---

## Regras não negociáveis

- Não mover lógica de negócio para o CLI.
- Não misturar UI com core.
- Não acessar output fora de config.OUTPUT_DIR.
- Não adicionar dependências desnecessárias.
- Manter nomes claros e sem abreviações confusas.
