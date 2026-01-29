# Logs e auditoria

Estrutura dos arquivos **logs.json** e **custody.json** gerados em cada sessão.

**Autoria:** AnswrSe3kr

---

## logs.json

Log operacional estruturado da execução.

### Estrutura

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `versao_estrutura` | int | Versão do formato (atual: 1). |
| `sessao` | str \| null | Identificador da sessão (ex.: `arquivo-20260129-143022`). |
| `inicio` | str | ISO 8601 do primeiro registro. |
| `entradas` | array | Lista de entradas de log. |
| `resumo` | object | Contagem por nível: `DEBUG`, `INFO`, `WARNING`, `ERROR`. |

### Cada entrada em `entradas`

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `timestamp` | str | Data/hora legível (`YYYY-MM-DD HH:MM:SS`). |
| `timestamp_iso` | str | ISO 8601 para parsing. |
| `level` | str | DEBUG, INFO, WARNING ou ERROR. |
| `message` | str | Mensagem. |
| `step` | str | (Opcional) Fase do pipeline (hash, extract, validate, analysis, output, fim). |
| `extra` | object | (Opcional) Dados estruturados (ex.: encoding, arquivo, contagem). |

### Exemplo

```json
{
  "versao_estrutura": 1,
  "sessao": "dados-20260129-143022",
  "inicio": "2026-01-29T14:30:22.123456",
  "entradas": [
    {
      "timestamp": "2026-01-29 14:30:22",
      "timestamp_iso": "2026-01-29T14:30:22.123456",
      "level": "INFO",
      "message": "Início do processamento: /path/to/file.txt",
      "extra": { "arquivo": "/path/to/file.txt" }
    },
    {
      "timestamp": "2026-01-29 14:30:23",
      "timestamp_iso": "2026-01-29T14:30:23.456789",
      "level": "INFO",
      "message": "Hash SHA-256 do arquivo calculado",
      "step": "hash"
    }
  ],
  "resumo": {
    "DEBUG": 0,
    "INFO": 12,
    "WARNING": 0,
    "ERROR": 0
  }
}
```

---

## custody.json

Cadeia de custódia forense: eventos sequenciais e metadados para rastreabilidade.

### Estrutura raiz

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `versao_estrutura` | int | Versão do formato (atual: 1). |
| `cabecalho` | object | Dados da execução (início, fim, arquivo, hash). |
| `eventos` | array | Eventos em ordem cronológica, com `ordem` 1-based. |
| `metadados` | object | Ambiente, usuário, hashes dos outputs. |

### Cabeçalho

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `data_hora_inicio` | str | Início do processamento. |
| `data_hora_fim` | str | Fim do processamento. |
| `arquivo_processado` | str | Caminho do arquivo de entrada. |
| `hash_sha256_arquivo` | str | SHA-256 do arquivo de entrada. |
| `id_sessao` | str | Identificador da sessão. |

### Cada evento em `eventos`

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `ordem` | int | Ordem sequencial (1, 2, 3, …). |
| `timestamp` | str | Data/hora legível. |
| `timestamp_iso` | str | ISO 8601. |
| `evento` | str | Tipo: INÍCIO, LEITURA, EXTRAÇÃO, VALIDAÇÃO, ANÁLISE, OUTPUT_GERADO, HASH_OUTPUTS, FIM. |
| `descricao` | str | Descrição textual. |
| `detalhes` | object | (Opcional) Dados estruturados (ex.: linhas, candidatos, encoding). |

### Metadados

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `hostname` | str | Nome da máquina. |
| `usuario` | str | Usuário do SO. |
| `sistema_operacional` | str | Ex.: Linux, Darwin. |
| `python_version` | str | Versão do Python. |
| `versao_aplicativo` | str | Versão do Email Extractor. |
| `timestamp_geracao` | str | ISO 8601 da geração do arquivo. |
| `hashes_outputs` | object | Nome do arquivo → SHA-256 (report.html, emails.txt, logs.json, custody.json). |
| `id_sessao` | str | Id da sessão. |

### Exemplo (trecho)

```json
{
  "versao_estrutura": 1,
  "cabecalho": {
    "data_hora_inicio": "2026-01-29 14:30:22",
    "data_hora_fim": "2026-01-29 14:30:25",
    "arquivo_processado": "/path/to/file.txt",
    "hash_sha256_arquivo": "abc123...",
    "id_sessao": "dados-20260129-143022"
  },
  "eventos": [
    {
      "ordem": 1,
      "timestamp": "2026-01-29 14:30:22",
      "timestamp_iso": "2026-01-29T14:30:22.123456",
      "evento": "INÍCIO",
      "descricao": "Processamento iniciado. Encoding: utf-8",
      "detalhes": { "encoding": "utf-8" }
    },
    {
      "ordem": 2,
      "timestamp": "2026-01-29 14:30:23",
      "timestamp_iso": "2026-01-29T14:30:23.456789",
      "evento": "LEITURA",
      "descricao": "150 linhas lidas",
      "detalhes": { "linhas": 150, "streaming": false }
    }
  ],
  "metadados": {
    "hostname": "host.local",
    "usuario": "user",
    "hashes_outputs": {
      "report.html": "...",
      "emails.txt": "...",
      "logs.json": "...",
      "custody.json": "..."
    },
    "id_sessao": "dados-20260129-143022"
  }
}
```

---

## Uso programático

- **Logs:** use `entradas` para exibir ou filtrar por `level`/`step`; use `resumo` para dashboards (ex.: quantidade de ERROR).
- **Auditoria:** use `eventos` em ordem (`ordem`) para reconstruir o fluxo; use `detalhes` para métricas (linhas, candidatos, e-mails válidos); use `hashes_outputs` para verificação de integridade dos arquivos gerados.
