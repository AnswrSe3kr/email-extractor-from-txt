# Tratamentos de erros

Como os erros são tratados no Email Extractor from TXT: exceções, **mensagens amigáveis ao usuário** (não técnicas) e comportamento da CLI.

**Autoria:** AnswrSe3kr

---

## Exceções do projeto

Todas as exceções customizadas herdam de **`EmailExtractorError`** (`core.exceptions`).

| Exceção                  | Quando ocorre                                      |
|--------------------------|----------------------------------------------------|
| `InputFileNotFoundError` | Arquivo de entrada não existe ou não é arquivo     |
| `InvalidFileError`       | Entrada não é arquivo regular ou extensão ≠ .txt   |
| `EncodingError`          | Falha ao ler o arquivo (encoding/leitura)         |
| `OutputIOError`         | Falha ao escrever algum output (emails.txt, report.html, logs.json, custody.json) |

---

## Onde as exceções são lançadas

### Core

- **io.read_file / read_file_streaming** — `InputFileNotFoundError` (arquivo não existe), `InvalidFileError` (não é arquivo ou extensão inválida), `EncodingError` (erro ao ler com o encoding).
- **io.detect_encoding** — em caso de falha, retorna `"utf-8"` (não lança).
- **sanitization.sanitize_filename** — `InvalidFileError` se nome vazio ou inválido.
- **pipeline.run** — `InputFileNotFoundError` se arquivo não existe ou não é arquivo; `OutputIOError` ao falhar escrita de emails.txt, report.html, ou ao propagar falha de write_logs_json / write_custody_json.
- **report.html.generate_report** — `OutputIOError` ao falhar escrita do HTML.
- **audit.write_logs_json / write_custody_json** — `OutputIOError` ao falhar escrita do JSON.

### CLI

- A CLI **não** lança exceções para o usuário; ela **captura** as exceções do pipeline (e da criação da pasta de saída) e exibe cards de erro.

---

## Tratamento na CLI

Antes de chamar o pipeline, a CLI valida argumentos e **exibe mensagens diretamente** (sem exceção) em caso de:

- Arquivo não existe
- Não é arquivo regular
- Extensão diferente de .txt
- Sem permissão de leitura
- Falha ao criar a pasta de saída (`OSError` ao criar `output/`)

Em todos esses casos: **error_card** (Rich) + **sys.exit(1)**.

Durante o **pipeline.run()**, qualquer exceção é capturada e mapeada para um **card de erro com mensagens amigáveis** (sem jargão técnico para o usuário):

| Exceção capturada       | Título do card           | Mensagem / sugestão exibida                                         |
|-------------------------|---------------------------|---------------------------------------------------------------------|
| `InputFileNotFoundError`| Arquivo não encontrado   | Verifique o caminho e se o arquivo existe.                           |
| `InvalidFileError`      | Arquivo inválido         | Informe o caminho de um arquivo .txt existente.                    |
| `EncodingError`         | Problema ao ler o arquivo | Tente salvar o arquivo em UTF-8 no seu editor e execute novamente. |
| `OutputIOError`        | Erro ao salvar resultados | Verifique permissão de escrita na pasta de saída. Detalhes em logs.json. |
| `EmailExtractorError`   | Erro                     | Verifique o arquivo de entrada e tente novamente.                    |
| `Exception`             | Erro inesperado          | Consulte o arquivo logs.json na pasta de saída (se existir) para mais detalhes. |

A ordem dos `except` é da mais específica para a mais genérica; `OutputIOError` vem antes de `EmailExtractorError` para ter mensagem própria.

Em **qualquer** erro: **sys.exit(1)**.

---

## Comportamento no pipeline em falha de escrita

- **emails.txt:** tentativa de escrita; em `OSError`, entrada ERROR no buffer de log, depois `OutputIOError` é lançada (pipeline interrompido, CLI exibe card).
- **report.html:** idem; em `OSError` ou `OutputIOError` da `generate_report`, entrada ERROR no log, depois relançamento de `OutputIOError`.
- **logs.json:** escrita após os outros; se falhar, `write_logs_json` lança `OutputIOError` (não silencia). Pode ocorrer após report.html já ter sido gerado.
- **custody.json:** se `write_custody_json` falhar, lança `OutputIOError`. O pipeline não atualiza `output_hashes` com custody.json nesse caso.

Ou seja: falhas de I/O em outputs **interrompem** o pipeline e são reportadas ao usuário; quando possível, o erro é registrado no buffer de log antes de lançar.

---

## Log de erros

- Erros de escrita são registrados no **buffer de log** com nível **ERROR**, step **output** e, quando aplicável, **extra** com nome do arquivo.
- Se **logs.json** for escrito com sucesso antes do erro (por exemplo, erro só ao escrever custody.json), a entrada de ERROR pode constar em logs.json na próxima escrita; se a falha for na própria escrita de logs.json, essa entrada ficará apenas em memória e o usuário verá o card de OutputIOError na CLI.

---

## Resumo

- **Validação de entrada** e **criação da pasta de saída:** tratadas na CLI com mensagens claras e exit 1.
- **Exceções do pipeline:** todas capturadas na CLI e convertidas em card de erro + exit 1.
- **OutputIOError** usada para qualquer falha de escrita de arquivo de saída; **EncodingError** para falha de leitura; **InputFileNotFoundError** e **InvalidFileError** para entrada inválida.
- Nenhum erro é ignorado silenciosamente na CLI; o usuário sempre recebe feedback visual e código de saída 1 em caso de falha.
