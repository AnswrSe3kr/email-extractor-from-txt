# FAQ — Perguntas frequentes

Respostas às dúvidas mais comuns sobre o Email Extractor from TXT.

**Autoria:** AnswrSe3kr

---

## Formato e entrada

### O projeto aceita apenas arquivo .txt?

**Sim.** O projeto aceita **apenas arquivos com extensão .txt**. PDF, DOC, DOCX, CSV, HTML e outros formatos não são suportados. Se você tiver o conteúdo em outro formato, exporte ou copie o texto para um arquivo .txt e use esse arquivo.

### Posso usar caminho absoluto ou relativo?

**Sim.** O argumento pode ser caminho absoluto (ex.: `/home/usuario/lista.txt` ou `C:\Users\Usuario\lista.txt`) ou relativo ao diretório atual (ex.: `dados.txt`). Se o caminho tiver espaços, use aspas: `python main.py "Meus Documentos/lista.txt"`.

### O arquivo precisa estar em UTF-8?

**Não obrigatoriamente.** O projeto detecta o encoding automaticamente (via chardet) e usa UTF-8 como fallback. Se aparecer "Problema ao ler o arquivo" (erro de encoding), tente salvar o arquivo em UTF-8 no seu editor e execute novamente.

---

## Execução e saída

### Onde os resultados são salvos?

Sempre na pasta **`output/`** (dentro do diretório de trabalho atual). Cada execução gera uma **subpasta de sessão** com nome no formato `nome-do-arquivo-YYYYMMDD-HHMMSS`. Exemplo: ao processar `dados.txt` às 14:30 do dia 29/01/2026, a pasta será `output/dados-20260129-143030/`.

### Quais arquivos são gerados?

Em cada pasta de sessão: **report.html** (relatório interativo), **emails.txt** (lista de e-mails válidos, um por linha), **logs.json** (log da execução) e **custody.json** (cadeia de custódia forense). Todos em UTF-8.

### Posso rodar em Linux, macOS e Windows?

**Sim.** O projeto funciona nos três sistemas. O comando do Python pode variar: em Linux e macOS costuma ser `python3`; no Windows pode ser `python` ou `py`. Ver [EXECUCAO_SO.md](EXECUCAO_SO.md) para detalhes por plataforma.

### O que é a flag `--streaming`?

Modo **linha a linha** para arquivos muito grandes. Reduz o uso de memória. Use: `python main.py arquivo_grande.txt --streaming`. Para arquivos pequenos ou médios, o modo normal é suficiente.

---

## Validação e resultados

### Por que alguns e-mails do arquivo não aparecem no resultado?

Apenas e-mails que passam na **validação de sintaxe** (regex avançado) e na **validação estrutural de domínio** (labels + TLD entre 2 e 24 caracteres) entram no resultado. Endereços malformados, sem domínio válido ou com TLD inválido são descartados. O projeto **não** consulta DNS/MX; a validação é apenas estrutural e de sintaxe. Prefixos como `email=`, `e-mail=` ou `mail=` são removidos antes da validação (ex.: `email=nf@...` vira `nf@...`).

### O que é "regex avançado"?

É a validação de e-mail em duas etapas: (1) filtro por **regex** (formato local@domínio.tld) e (2) **email-validator** (se instalado), para sintaxe e normalização, sem consulta a rede. Se a biblioteca não estiver instalada, só a regex é usada.

### O projeto acessa a internet?

**Não.** A extração, validação, análise e geração de relatórios funcionam **offline**. Nenhuma consulta DNS ou MX é feita.

---

## Erros e códigos de saída

### O que significa código de saída 0 e 1?

- **0** — Sucesso; processamento concluído.
- **1** — Erro (validação do argumento ou exceção durante o processamento). A CLI exibe um card de erro com mensagem amigável e sugestão.

### Apareceu "Formato não aceito". O que fazer?

O arquivo informado **não tem extensão .txt**. Renomeie ou salve o arquivo como `.txt` e tente novamente.

### Apareceu "Problema ao ler o arquivo". O que fazer?

Houve falha na **codificação do texto**. Tente salvar o arquivo em **UTF-8** no seu editor (Bloco de Notas, VS Code, etc.) e execute novamente.

### Apareceu "Erro ao salvar resultados". O que fazer?

O programa não conseguiu **gravar** os arquivos de saída (report.html, emails.txt, etc.). Verifique se você tem **permissão de escrita** na pasta `output/` (ou no diretório atual, se `output/` for criada ali). Detalhes podem constar em **logs.json** na pasta de sessão, se ela tiver sido criada.

---

## Relatório e auditoria

### O que é o report.html?

É o **relatório HTML** com análise dos e-mails: resumo (ocorrências, únicos, domínios), top domínios, lista de e-mails com filtros, análise de padrões, classificação e prefixos de risco. Abra no navegador para visualização interativa (design Apple-like).

### Para que servem logs.json e custody.json?

- **logs.json** — Log operacional da execução (etapas, mensagens, níveis DEBUG/INFO/WARNING/ERROR). Útil para auditoria e diagnóstico de erros.
- **custody.json** — Cadeia de custódia forense: eventos em ordem, hashes SHA-256 do arquivo original e dos arquivos gerados. Útil para rastreabilidade e integridade.

### O hash SHA-256 é exibido onde?

No **relatório HTML** (rodapé), no **card de hash** ao final da execução no terminal, no **resumo executivo** e no **cabeçalho** do custody.json. Serve para verificar que o arquivo processado é o mesmo em execuções futuras.

---

## Dependências e instalação

### Quais são as dependências?

**rich** (terminal colorido e painéis), **chardet** (detecção de encoding) e **email-validator** (validação de sintaxe de e-mail). Instale com: `pip install -r requirements.txt`.

### Preciso de Python 3.10 ou superior?

**Sim.** O projeto exige Python 3.10 ou superior.

---

## Mais informação

- **Uso da CLI:** [CLI.md](CLI.md)
- **Execução por SO:** [EXECUCAO_SO.md](EXECUCAO_SO.md)
- **Saída e arquivos gerados:** [OUTPUT.md](OUTPUT.md)
- **Tratamento de erros:** [TRATAMENTOS_DE_ERROS.md](TRATAMENTOS_DE_ERROS.md)
- **Validação de e-mail e domínio:** [VALIDACAO_EMAIL.md](VALIDACAO_EMAIL.md)
