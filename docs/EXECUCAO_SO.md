# Execução por sistema operacional

Como instalar e executar o Email Extractor from TXT em **Linux**, **macOS** e **Windows**.

**Autoria:** AnswrSe3kr

---

## Requisitos comuns

- **Python 3.10 ou superior** — [python.org](https://www.python.org/downloads/).
- **pip** — Gerenciador de pacotes (geralmente incluído com o Python).
- **Arquivo de entrada:** o projeto **aceita apenas arquivos com extensão .txt**. Outros formatos (PDF, DOC, CSV, etc.) não são suportados.
- Dependências do projeto: `rich`, `chardet`, `email-validator` (instaladas via `requirements.txt`).

Verifique a versão do Python no terminal:

```bash
# Linux e macOS
python3 --version

# Windows (Prompt de Comando ou PowerShell)
py --version
# ou
python --version
```

---

## Linux

### Instalação das dependências

Abra um terminal (Bash, Zsh, etc.) e navegue até a pasta do projeto:

```bash
cd /caminho/para/email_extract_from_txt/email_extractor
pip install -r requirements.txt
```

Ou use um ambiente virtual (recomendado):

```bash
cd /caminho/para/email_extract_from_txt/email_extractor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Execução

```bash
# A partir da pasta email_extractor/
python3 main.py arquivo.txt
python3 main.py arquivo.txt --streaming
```

**Caminhos:** use caminho absoluto ou relativo. Se o caminho tiver espaços, use aspas:

```bash
python3 main.py "/home/usuario/Meus Documentos/lista.txt"
```

**Saída:** os arquivos são gerados em `./output/` (relativo ao diretório de trabalho atual). O projeto usa `config.OUTPUT_DIR`, que por padrão é `{diretório_atual}/output`.

### Pacote instalado (opcional)

Se você instalou o pacote com `pip install -e .` (modo editável):

```bash
email-extractor arquivo.txt
email-extractor arquivo.txt --streaming
```

---

## macOS

### Instalação das dependências

Abra o **Terminal** (ou iTerm, etc.) e navegue até a pasta do projeto:

```bash
cd /caminho/para/email_extract_from_txt/email_extractor
pip3 install -r requirements.txt
```

Ou use um ambiente virtual (recomendado):

```bash
cd /caminho/para/email_extract_from_txt/email_extractor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

No macOS, o comando do interpretador costuma ser **`python3`** (e não `python`), principalmente se houver mais de uma versão do Python instalada.

### Execução

```bash
# A partir da pasta email_extractor/
python3 main.py arquivo.txt
python3 main.py arquivo.txt --streaming
```

**Caminhos:** use aspas se o caminho tiver espaços (ex.: pastas no Desktop):

```bash
python3 main.py "/Users/sofiavieiramachado/Desktop/relatorio-mp-11/Precon Pre-fabricados Ltda.txt"
```

**Saída:** em `./output/` (relativo ao diretório atual). A pasta de sessão terá o formato `nome-arquivo-YYYYMMDD-HHMMSS`.

### Pacote instalado (opcional)

Se você instalou com `pip install -e .`:

```bash
email-extractor arquivo.txt
email-extractor arquivo.txt --streaming
```

---

## Windows

### Instalação das dependências

Abra o **Prompt de Comando** (cmd) ou o **PowerShell** e navegue até a pasta do projeto:

```cmd
cd C:\caminho\para\email_extract_from_txt\email_extractor
pip install -r requirements.txt
```

Ou use o **launcher** `py` (se instalado):

```cmd
py -m pip install -r requirements.txt
```

Ambiente virtual (recomendado):

```cmd
cd C:\caminho\para\email_extract_from_txt\email_extractor
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

No PowerShell, para ativar o venv:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Execução

No Windows, o interpretador pode ser **`python`** ou **`py`** (launcher). Use o que estiver configurado no seu sistema:

```cmd
python main.py arquivo.txt
python main.py arquivo.txt --streaming
```

Ou com o launcher:

```cmd
py main.py arquivo.txt
py main.py arquivo.txt --streaming
```

**Caminhos:** use aspas se o caminho tiver espaços:

```cmd
python main.py "C:\Users\Usuario\Meus Documentos\lista.txt"
```

**Barras:** o projeto aceita tanto `\` quanto `/` em caminhos no Windows (Path do Python normaliza internamente).

**Saída:** em `.\output\` (relativo ao diretório atual). A pasta de sessão terá o formato `nome-arquivo-YYYYMMDD-HHMMSS`.

### Pacote instalado (opcional)

Se você instalou com `pip install -e .`:

```cmd
email-extractor arquivo.txt
email-extractor arquivo.txt --streaming
```

---

## Resumo por plataforma

| Item        | Linux     | macOS     | Windows        |
|------------|-----------|-----------|-----------------|
| Interpretador | `python3` | `python3` | `python` ou `py` |
| Ativar venv | `source .venv/bin/activate` | `source .venv/bin/activate` | `.venv\Scripts\activate` (cmd) ou `Activate.ps1` (PowerShell) |
| Caminhos com espaços | Aspas `"..."` | Aspas `"..."` | Aspas `"..."` |
| Saída      | `./output/` | `./output/` | `.\output\` |

---

## Ajuda e códigos de saída

Em qualquer sistema:

```bash
# Linux / macOS
python3 main.py -h

# Windows
python main.py -h
# ou
py main.py -h
```

- **Código 0** — Sucesso; processamento concluído.
- **Código 1** — Erro (validação de argumento ou exceção no pipeline).

Ver [CLI.md](CLI.md) e [TRATAMENTOS_DE_ERROS.md](TRATAMENTOS_DE_ERROS.md) para detalhes.
