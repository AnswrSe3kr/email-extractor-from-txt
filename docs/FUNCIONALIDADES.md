# Funcionalidades

Lista das funcionalidades do Email Extractor from TXT.

**Autoria:** AnswrSe3kr

---

## 1. Extração de e-mails

- **Regex RFC-like** para identificação de endereços de e-mail no texto.
- Suporte a **mailto:**, aspas na parte local, TLDs longos; **normalização de prefixos** `email=`, `e-mail=`, `mail=` (ex.: `email=nf@...` → `nf@...`).
- **Contagem de ocorrências** por candidato e referência às linhas de origem.
- Modo **normal** (arquivo inteiro em memória) e modo **streaming** (linha a linha) para arquivos grandes.

---

## 2. Validação

- **E-mail:** sintaxe via regex avançado (regex + email-validator: normalização, sem consulta DNS/MX).
- **Domínio:** validação **apenas estrutural** (labels + TLD 2–24 caracteres), sem tldextract nem cache de domínio.
- **Cache** apenas para e-mail (evita reprocessamento de candidatos repetidos).
- Rejeitados descartados; apenas e-mails válidos e com domínio válido seguem para análise e saída.

---

## 3. Análise

- **Padrões de prefixo (parte local):** nome.sobrenome, setorial (contato, financeiro, suporte, etc.), fiscal (nfe, nf), serviço (sac, cobrança), nome123, outro.
- **Classificação por tipo:** corporate, personal, temporary, disposable, suspicious.
- **Estatísticas:** total de ocorrências, e-mails únicos, domínios únicos, top domínios, top padrões de prefixo.
- **Agrupamento por departamento:** `by_department` (Atendimento, Comercial, Financeiro, Fiscal, RH, Comunicação, Operações, Individuais/Outros), `department_counts`, `generic_contact_emails` (contato@, info@) com recomendação de setores específicos.
- **Comprimento:** mínimo, máximo e média (e-mail completo e parte local).
- **Melhores práticas:** identificação de e-mails com prefixo profissional vs. a revisar.
- **Prefixos genéricos de risco:** detecção de adm@, info@, contact@, etc., para alerta de SPAM/segurança.
- **Score de risco** para e-mails classificados como suspicious (heurísticas: dígitos, tamanho do prefixo).

---

## 4. Auditoria e rastreabilidade

- **Hash SHA-256** do arquivo de entrada.
- **Log estruturado (logs.json):** sessão, timestamps ISO, fase do pipeline (step), dados extras (extra), resumo por nível (DEBUG, INFO, WARNING, ERROR).
- **Cadeia de custódia (custody.json):** cabeçalho (início, fim, arquivo processado, hash), eventos sequenciais (ordem, timestamp, tipo, descrição, detalhes), metadados (ambiente, hashes dos outputs).
- **Hashes SHA-256** de todos os arquivos gerados (report.html, emails.txt, logs.json, custody.json) registrados na cadeia de custódia.

---

## 5. Relatório HTML

- **Design Apple-like:** CSS inline, glassmorphism, gradientes, tabelas sortáveis.
- **Conteúdo:** resumo (ocorrências, e-mails únicos, domínios), Top 5 domínios, lista de e-mails com filtros (busca, domínio, tipo), E-mails por domínio (toggle para expandir detalhes), card **Departamentos identificados** (quantidade por setor), recomendação para contato genérico (contato@/info@ → setores específicos), Análise de padrões (top padrões, estatísticas de comprimento, tipos e distribuição), Classificação de e-mails (quantidade e percentual por tipo), card de Prefixos genéricos de risco (quando houver).
- **Interatividade:** ordenação por coluna, filtros em tempo real, expansão/ocultação por domínio.
- **Footer:** data/hora de geração, hash SHA-256 do arquivo original, versão e autoria.

---

## 6. Interface CLI (Rich) — visual Apple-like

- **Todas as mensagens possuem emojis** — Banner, informações, etapas, cards e erros usam o Emoji Registry (nenhum emoji hardcoded).
- **Visual Apple-like** — Painéis com bordas arredondadas, padding generoso, paleta consistente (azul, verde, vermelho, cinza).
- **Banner** com nome e versão (com emoji).
- **Bloco de informações** iniciais: arquivo, tamanho, encoding, pasta de saída (cada linha com emoji).
- **Barra de progresso** com 6 etapas do pipeline (hash, extract, validate, domains, analysis, report), cada etapa com emoji.
- **Cards de resumo** ao final: estatísticas, top domínios (medalhas), arquivos gerados, hash do arquivo original, resumo executivo — todos com emojis nos títulos e onde aplicável.
- **Mensagem de conclusão** com emoji e caminho da pasta de sessão.
- **Tratamento de erros** com cards de erro (emoji no título) e código de saída 1.

---

## 7. Saída em pasta de sessão

- Cada execução gera uma pasta em `output/` com nome `{nome-arquivo}-{YYYYMMDD-HHMMSS}`.
- Arquivos gerados: **report.html**, **emails.txt**, **logs.json**, **custody.json**.
- Nenhuma sobrescrita entre execuções; cada sessão é isolada.

---

## 8. Funcionamento offline

- Validação de e-mail **sem consulta DNS/MX** (check_deliverability=False).
- Não há dependência de rede para extração, validação, análise ou geração de relatórios.

---

## 9. Documentação integrada

- **CLI.md** — uso da linha de comando, argumentos, barra de progresso, resumo executivo, códigos de saída.
- **OUTPUT.md** — estrutura da pasta de sessão e dos arquivos gerados (report.html, emails.txt, logs.json, custody.json).
- **ESTRUTURA_EMAIL_CORPORATIVO.md** — estrutura do e-mail, exemplos profissionais, melhores práticas, setores reconhecidos, prefixos de risco.
- **LOGS_E_AUDITORIA.md** — formato de logs.json e custody.json.
- **VALIDACAO_EMAIL.md** — critérios de validação de e-mail (regex avançado) e domínio (apenas estrutural, sem tldextract nem cache).
- **API.md**, **ARCHITECTURE.md** — API e arquitetura do projeto.
- **FLUXO_DE_FUNCIONAMENTO.md** — fluxo da CLI ao pipeline e saída.
