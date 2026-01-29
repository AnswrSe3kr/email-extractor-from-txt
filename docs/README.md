# Documentação — Email Extractor from TXT

Índice da documentação do projeto. Todas as referências à validação de domínio indicam **validação apenas estrutural** (labels + TLD 2–24 chars), sem tldextract nem cache.

**Autoria:** AnswrSe3kr

---

## Uso e interface

| Documento | Descrição |
|----------|------------|
| [FAQ.md](FAQ.md) | Perguntas frequentes: formato aceito, execução, saída, validação, erros, dependências. |
| [UX-UI.md](UX-UI.md) | Experiência e interface: CLI (visual Apple-like, emojis, cards), relatório HTML, consistência e acessibilidade. |
| [EXECUCAO_SO.md](EXECUCAO_SO.md) | Execução do projeto em Linux, macOS e Windows: instalação, venv, comandos e caminhos por plataforma. |
| [CLI.md](CLI.md) | Interface de linha de comando: argumentos, flags, barra de progresso (6 etapas), resumo executivo, códigos de saída (0/1). |
| [OUTPUT.md](OUTPUT.md) | Estrutura da pasta de sessão e dos arquivos gerados (report.html, emails.txt, logs.json, custody.json). |
| [FLUXO_DE_FUNCIONAMENTO.md](FLUXO_DE_FUNCIONAMENTO.md) | Fluxo da entrada à saída: CLI → pipeline → core → outputs. |

---

## Funcionalidades e arquitetura

| Documento | Descrição |
|----------|------------|
| [FUNCIONALIDADES.md](FUNCIONALIDADES.md) | Lista de funcionalidades: extração, validação (regex avançado + estrutural de domínio), análise, auditoria, relatório HTML, CLI. |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Arquitetura modular, camadas (CLI, pipeline, core, report, ui) e fluxo de dados. |
| [API.md](API.md) | Módulos e funções públicas: pontos de entrada, core (io, extractor, validators, analysis, audit, hashing, sanitization), report, ui, config. |

---

## Validação e regras

| Documento | Descrição |
|----------|------------|
| [VALIDACAO_EMAIL.md](VALIDACAO_EMAIL.md) | Validação de e-mail (regex avançado) e de domínio (apenas estrutural, sem tldextract nem cache). |
| [ESTRUTURA_EMAIL_CORPORATIVO.md](ESTRUTURA_EMAIL_CORPORATIVO.md) | Estrutura e melhores práticas de e-mail corporativo (.com.br), setores reconhecidos, prefixos de risco. |

---

## Auditoria e erros

| Documento | Descrição |
|----------|------------|
| [LOGS_E_AUDITORIA.md](LOGS_E_AUDITORIA.md) | Estrutura de logs.json e custody.json (campos, exemplos, uso programático). |
| [TRATAMENTOS_DE_ERROS.md](TRATAMENTOS_DE_ERROS.md) | Exceções do projeto, onde são lançadas, tratamento na CLI, códigos de saída. |

---

## Manutenção

| Documento | Descrição |
|----------|------------|
| [PUBLICAR_GITHUB.md](PUBLICAR_GITHUB.md) | Como publicar o projeto no GitHub (AnswrSe3kr). |
| [DIRETRIZES/README.md](DIRETRIZES/README.md) | Referência rápida a todos os documentos da pasta docs/. |
