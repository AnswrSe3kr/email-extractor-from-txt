# Changelog

Todas as mudanças notáveis do projeto são documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/).

## [Unreleased]

### Adicionado

- **Normalização de prefixo `email=`:** extração passa a remover prefixos `email=`, `e-mail=`, `mail=` (ex.: `email=nf@tslogistica.com.br` → `nf@tslogistica.com.br`).
- **Análise por departamento:** agrupamento de e-mails por setor (Atendimento, Comercial, Financeiro, Fiscal, RH, Comunicação, Operações, Individuais/Outros); card **Departamentos identificados** no report.html; lista `generic_contact_emails` para contato genérico (contato@, info@) com recomendação de setores específicos.
- **Documentação:** FAQ.md (perguntas frequentes), UX-UI.md (experiência e interface), EXECUCAO_SO.md (execução em Linux, macOS e Windows).
- **CLI visual Apple-like:** painéis com bordas arredondadas (`box.ROUNDED`), padding consistente, paleta unificada; todas as mensagens com emojis via Emoji Registry.

### Alterado

- **Validação de domínio:** removido tldextract e cache de domínio. Validação **apenas estrutural** (labels + TLD 2–24 chars), evitando PermissionError e falhas de cache.
- **Mensagens de erro:** todas as mensagens ao usuário passaram a ser amigáveis e não técnicas (títulos e sugestões em linguagem natural, sem expor exceções brutas).
- **Formato aceito:** documentado explicitamente que o projeto aceita **apenas arquivos .txt** (README, CLI.md, EXECUCAO_SO.md, TRATAMENTOS_DE_ERROS.md).
- **ESTRUTURA_EMAIL_CORPORATIVO.md:** reestruturado com Local-part / @ / Domínio; formatos (Nome único, Nome+Sobrenome, Inicial+Sobrenome, Departamentos, Contato geral); nova seção **Como melhorar a análise e identificação dos departamentos** (contato@/info@ → setores específicos).
- Dependências: removido `tldextract` de requirements.txt e pyproject.toml.
- Documentação: README, API, ARCHITECTURE, CLI, OUTPUT, FLUXO_DE_FUNCIONAMENTO, FUNCIONALIDADES, VALIDACAO_EMAIL, LOGS_E_AUDITORIA, TRATAMENTOS_DE_ERROS, ESTRUTURA_EMAIL_CORPORATIVO, SUGESTOES_MELHORIAS, DIRETRIZES, FAQ, UX-UI, EXECUCAO_SO atualizados.

## [1.0.0] - 2026-01-29

### Adicionado

- Ferramenta CLI para extração de e-mails a partir de arquivos .txt
- Validação de e-mails (regex avançado) e domínios (tldextract)
- Análise de padrões de prefixo e classificação (corporate, personal, temporary, disposable, suspicious)
- Relatório HTML com design Apple-like (glassmorphism, tabelas sortáveis, filtros)
- Cadeia de custódia forense (custody.json) com hashes SHA-256 e eventos sequenciais
- Log operacional estruturado (logs.json) com sessão, resumo por nível e timestamps ISO
- Outputs em ./output/ por sessão: report.html, emails.txt, logs.json, custody.json
- Interface terminal com Rich e emojis sempre ativos
- Suporte a modo streaming para arquivos grandes (flag --streaming)
- **Barra de progresso** no CLI: 6 etapas do pipeline (hash, extract, validate, domains, analysis, report)
- **Resumo executivo** ao final de cada consulta: card único com arquivo, totais, top domínio, pasta de saída e hash
- **Comentários e emojis** em todos os arquivos Python (docstrings e comentários de seção)
- **Fallback na validação de domínio:** quando tldextract falha (ex.: cache bloqueado, PermissionError), usa validação estrutural (labels + TLD 2–24 chars) para aceitar .com.br, gmail.com, etc., garantindo extração mesmo em ambientes restritos
- Estrutura normativa: main.py, pyproject.toml, docs/, report/domain_html.py, .pre-commit-config.yaml
- Autoria: AnswrSe3kr

### Alterado (atualização do projeto)

- Documentação alinhada em todo o projeto: README, CHANGELOG, ARCHITECTURE, API, SUGESTOES_MELHORIAS para logs.json e custody.json.
- **Terminologia:** "(regex básica + email-validator)" substituído por **regex avançado** em código e documentação.
- Removido api_keys.json.example (projeto não utiliza APIs com chave).
- Versão em fonte única: `__init__.py` importa `VERSION` de `config.py`.
- README: estrutura completa de docs/, códigos de saída (0/1), links para documentação.
- pyproject.toml: classifier Python 3.13.
- docs/API.md: `pipeline.format_size`, `ui.messages.executive_summary_card`, `validate_domain_cached` (fallback tldextract).
- docs/CLI.md: barra de progresso (6 etapas), resumo executivo no fluxo de exibição.
- docs/VALIDACAO_EMAIL.md: fallback na validação de domínio quando tldextract falha.
- docs/SUGESTOES_MELHORIAS: itens de documentação e versão marcados como concluídos.

[1.0.0]: https://github.com/AnswrSe3kr/email-extractor-from-txt/releases/tag/v1.0.0
