# Output

Estrutura e conteúdo dos arquivos gerados em cada execução do Email Extractor from TXT. Os e-mails em **emails.txt** e **report.html** são os que passaram na validação de sintaxe (regex avançado) e na validação estrutural de domínio (sem tldextract nem cache).

**Autoria:** AnswrSe3kr

---

## Pasta de saída

- **Local:** `./output/` (diretório de trabalho atual; configurável em `config.OUTPUT_DIR`).
- **Nome da pasta de sessão:** `{nome-do-arquivo}-{YYYYMMDD-HHMMSS}`.
  - Exemplo: `dados.txt` executado em 29/01/2026 às 14:30:22 → `dados-20260129-143022`.
  - O nome do arquivo é sanitizado (caracteres inválidos removidos ou substituídos; tamanho limitado).

Cada execução gera **uma nova pasta**; não há sobrescrita entre execuções.

---

## Arquivos gerados

| Arquivo       | Descrição                                              |
|---------------|--------------------------------------------------------|
| **report.html** | Relatório HTML (Apple-like) com análise e tabelas     |
| **emails.txt** | Lista de e-mails válidos, um por linha, UTF-8          |
| **logs.json**  | Log operacional estruturado da sessão                  |
| **custody.json** | Cadeia de custódia forense (eventos e metadados)     |

Todos em UTF-8. Nenhum outro arquivo é criado na pasta da sessão pelo pipeline.

---

## report.html

- **Conteúdo:** resumo (ocorrências, e-mails únicos, domínios), Top 5 domínios, lista de e-mails com filtros (busca, domínio, tipo), E-mails por domínio (expansão por domínio), card **Departamentos identificados** (e-mails agrupados por setor: Atendimento, Comercial, Financeiro, etc.), recomendação para contato genérico (contato@, info@ → setores específicos), Análise de padrões (top padrões, estatísticas de comprimento, tipos e distribuição), Classificação de e-mails (quantidade e percentual por tipo), card de Prefixos genéricos de risco (se houver), rodapé com hash e versão. Os dados refletem o mesmo conjunto de e-mails válidos de **emails.txt** (validação de sintaxe + estrutural de domínio).
- **Formato:** HTML com CSS inline; tabelas sortáveis e filtros via JavaScript.
- **Uso:** abrir em navegador para visualização e análise interativa.

---

## emails.txt

- **Formato:** um e-mail por linha, ordenado alfabeticamente; última linha em branco.
- **Encoding:** UTF-8.
- **Conteúdo:** apenas os e-mails que passaram na **validação de sintaxe** (regex avançado) e na **validação estrutural de domínio** (labels + TLD 2–24 chars, sem tldextract nem cache); um único e-mail normalizado por endereço (sem duplicatas na lista).

---

## logs.json

- **Formato:** JSON com estrutura versionada (`versao_estrutura`: 1).
- **Campos principais:**
  - **sessao** — identificador da sessão (ex.: `dados-20260129-143022`).
  - **inicio** — timestamp ISO da primeira entrada.
  - **entradas** — array de entradas; cada uma com `timestamp`, `timestamp_iso`, `level` (DEBUG, INFO, WARNING, ERROR), `message`, e opcionalmente `step`, `extra`.
  - **resumo** — contagem por nível (DEBUG, INFO, WARNING, ERROR).
- **Uso:** auditoria operacional, análise de erros (resumo de ERROR/WARNING), rastreio por step. Ver **LOGS_E_AUDITORIA.md** para detalhes.

---

## custody.json

- **Formato:** JSON com estrutura versionada (`versao_estrutura`: 1).
- **Campos principais:**
  - **cabecalho** — data_hora_inicio, data_hora_fim, arquivo_processado, hash_sha256_arquivo, id_sessao.
  - **eventos** — array de eventos com **ordem** (1-based), timestamp, timestamp_iso, evento (INÍCIO, LEITURA, EXTRAÇÃO, VALIDAÇÃO, ANÁLISE, OUTPUT_GERADO, HASH_OUTPUTS, FIM), descricao, e opcionalmente **detalhes** (dados estruturados).
  - **metadados** — hostname, usuario, sistema_operacional, python_version, versao_aplicativo, timestamp_geracao, hashes_outputs (nome do arquivo → SHA-256), id_sessao.
- **Uso:** cadeia de custódia forense, verificação de integridade (hashes), reconstrução do fluxo da execução. Ver **LOGS_E_AUDITORIA.md** para detalhes.

---

## Hashes

- O **arquivo de entrada** tem seu hash SHA-256 calculado no início do pipeline; aparece no relatório HTML e no cabeçalho da custody.json.
- Os **arquivos gerados** (report.html, emails.txt, logs.json e, quando existir, custody.json) têm seus hashes SHA-256 calculados e registrados em **custody.json** (metadados.hashes_outputs).
- O hash de **custody.json** é calculado após sua escrita e incluído em **metadados.hashes_outputs** na própria custody.json (quando o arquivo existe após a escrita).

---

## Exemplo de estrutura no disco

```
output/
└── dados-20260129-143022/
    ├── report.html
    ├── emails.txt
    ├── logs.json
    └── custody.json
```

Nenhum subdiretório é criado dentro da pasta de sessão. Os arquivos antigos em pastas de sessões anteriores não são alterados por novas execuções.
