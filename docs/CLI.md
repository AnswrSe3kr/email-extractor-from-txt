# CLI

Documentação da interface de linha de comando do Email Extractor from TXT.

**Autoria:** AnswrSe3kr

---

## Formato de arquivo aceito

O projeto **aceita apenas arquivos com extensão .txt**. Arquivos em outros formatos (PDF, DOC, CSV, etc.) não são aceitos; a CLI exibe uma mensagem amigável pedindo que o usuário use um arquivo .txt.

---

## Uso básico

```bash
python main.py arquivo.txt
```

Ou, a partir do pacote instalado:

```bash
email-extractor arquivo.txt
```

---

## Argumentos

| Argumento   | Obrigatório | Descrição                    |
|------------|-------------|-----------------------------|
| `arquivo`  | Sim         | Caminho para o arquivo .txt |

O caminho pode ser absoluto ou relativo. O arquivo deve existir, ser um arquivo regular (não diretório), ter extensão `.txt` e permissão de leitura.

---

## Flags

| Flag           | Descrição                                                                 |
|----------------|---------------------------------------------------------------------------|
| `--streaming`  | Processamento linha a linha (recomendado para arquivos muito grandes)    |

Não há outras flags. A saída é **sempre** na pasta `./output/` (configurável via código em `config.OUTPUT_DIR`).

---

## Validações (antes do pipeline)

A CLI valida o argumento antes de chamar o pipeline. Em caso de falha, exibe um **card de erro** (Rich) e termina com código 1.

| Validação        | Mensagem de erro (título)   | Sugestão exibida                                      |
|------------------|-----------------------------|-------------------------------------------------------|
| Arquivo não existe | Arquivo não encontrado    | Verifique o caminho e se o nome do arquivo está correto. |
| Não é arquivo    | Entrada inválida            | Informe o caminho de um arquivo .txt.                 |
| Extensão ≠ .txt  | Formato não aceito          | Use um arquivo salvo como .txt e tente novamente.    |
| Sem permissão de leitura | Permissão negada   | Ajuste as permissões do arquivo ou use um usuário com acesso de leitura. |
| Falha ao criar pasta output | Erro ao criar pasta de saída | Verifique permissões do diretório ou altere o diretório de saída na configuração. |

---

## Fluxo de exibição (sucesso)

1. **Banner** — Nome do projeto e versão.
2. **Bloco de informações** — Arquivo (caminho absoluto), tamanho formatado, encoding detectado, pasta de saída (preview: `.../output/nome-YYYYMMDD-HHMMSS`).
3. **Barra de progresso** — 6 etapas do pipeline: hash, extract, validate, domains, analysis, report. Texto "Processando…" e avanço por etapa.
4. **Cards de resumo:**
   - Estatísticas: total de ocorrências, e-mails únicos, domínios únicos.
   - Top 5 domínios (ranking e quantidade).
   - Arquivos gerados: caminho de emails.txt, report.html, logs.json, custody.json e indicação de existência.
   - Hash SHA-256 do arquivo original.
5. **Resumo executivo** — Card único ao final: arquivo processado, totais, top domínio, pasta de saída e hash SHA-256.
6. **Rodapé de sucesso** — Mensagem de conclusão e caminho da pasta de sessão.

Os totais e listas exibidos referem-se aos e-mails que passaram na **validação de sintaxe** (regex avançado) e na **validação estrutural de domínio** (labels + TLD 2–24 chars, sem tldextract nem cache). Ver **VALIDACAO_EMAIL.md** e **OUTPUT.md**.

---

## Códigos de saída

| Código | Significado                              |
|--------|------------------------------------------|
| 0      | Sucesso — processamento concluído        |
| 1      | Erro — validação de argumento ou exceção no pipeline |

Em qualquer erro, a CLI exibe um card de erro e chama `sys.exit(1)`.

---

## Exemplos

```bash
# Arquivo no diretório atual
python main.py dados.txt

# Caminho absoluto
python main.py /caminho/para/lista.txt

# Modo streaming (arquivo grande)
python main.py backup_emails.txt --streaming
```

---

## Ajuda

```bash
python main.py -h
```

Exibe a descrição do programa, o argumento `arquivo`, a flag `--streaming` e exemplos de uso no epílogo.

---

## Visual Apple-like e emojis

- **Todas as mensagens do CLI possuem emojis** — Banner, bloco de informações, etapas do pipeline, cards de estatísticas, top domínios, arquivos gerados, hash, resumo executivo, rodapé de sucesso e cards de erro usam o **Emoji Registry** (`ui.emoji`); não há emojis hardcoded.
- **Visual Apple-like** — Painéis com bordas arredondadas (`box.ROUNDED`), padding generoso, paleta consistente (azul para destaque, verde para sucesso, vermelho para erro, cinza para neutro). O relatório HTML também segue estilo Apple-like (glassmorphism, gradientes).

## Dependências de interface

- **Rich** — Console colorido, tabelas (cards), barra de progresso, painéis arredondados.
- **Emoji Registry** (`ui.emoji`) — Emojis centralizados; **todas** as mensagens ao usuário usam emojis via `E.get()`.
- **ui.messages** — Funções de mensagem (banner, info_block, step_message, stats_card, top_domains_card, files_generated_card, hash_card, executive_summary_card, success_footer, error_card).

O CLI **não** contém lógica de extração, validação ou análise; apenas orquestra a chamada ao `pipeline.run()` e exibe resultados ou erros.
