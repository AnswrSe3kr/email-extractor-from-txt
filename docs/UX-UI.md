# UX-UI — Experiência e interface do usuário

Documentação da experiência do usuário (UX) e da interface (UI) do Email Extractor from TXT: CLI, relatório HTML e princípios de design.

**Autoria:** AnswrSe3kr

---

## Visão geral

O projeto oferece duas interfaces ao usuário:

1. **CLI (linha de comando)** — Uso principal: execução, feedback em tempo real, cards e mensagens no terminal (Rich).
2. **Relatório HTML** — Saída visual interativa: tabelas, filtros e análise (design Apple-like).

Ambas seguem princípios de **clareza**, **feedback imediato** e **consistência visual**.

---

## CLI — Interface de linha de comando

### Princípios de design

- **Visual Apple-like** — Painéis com bordas arredondadas, padding generoso e paleta consistente (azul para destaque, verde para sucesso, vermelho para erro, cinza para neutro).
- **Emojis em todas as mensagens** — Uso exclusivo do Emoji Registry; nenhum emoji hardcoded. Objetivo: reconhecimento rápido e tom amigável.
- **Mensagens amigáveis** — Erros e sugestões em linguagem não técnica; o usuário sempre recebe uma ação sugerida (ex.: "Tente salvar o arquivo em UTF-8").
- **Feedback por etapas** — Barra de progresso com 6 etapas (hash, extract, validate, domains, analysis, report) para indicar andamento sem poluir a tela.

### Fluxo de exibição (sucesso)

| Ordem | Elemento | Descrição |
|-------|----------|-----------|
| 1 | Banner | Nome do projeto e versão (emoji 🚀), painel azul arredondado. |
| 2 | Bloco Informações | Arquivo (caminho), tamanho, encoding, pasta de saída; cada linha com emoji (📄, 📦, 🔤, 📁); título ℹ️ Informações. |
| 3 | Etapas + barra de progresso | Cada etapa com emoji (🔐, 📧, 🧪, 🌐, 🧠, 📊); barra "Processando…" com ⏳; avanço por etapa. |
| 4 | Card Estatísticas | Total de ocorrências, e-mails únicos, domínios únicos; título 📊 Estatísticas; borda verde. |
| 5 | Card Top 5 domínios | Tabela com medalhas 🥇🥈🥉; título 📊 Top 5 domínios; borda azul. |
| 6 | Card Arquivos gerados | Caminhos e status ✅/❌; título 📁 Arquivos gerados; borda cinza. |
| 7 | Card Hash | SHA-256 do arquivo original; título 🔐 Hash SHA-256; borda cinza. |
| 8 | Resumo executivo | Card único com arquivo, totais, top domínio, pasta de saída e hash; título 📊 Resumo executivo; borda verde. |
| 9 | Rodapé | Mensagem ✅ Concluído + caminho da pasta de saída. |

### Fluxo de exibição (erro)

- **Card de erro** (borda vermelha, título com ❌): título do erro, mensagem amigável e linha de sugestão (ex.: "Verifique o caminho e se o nome do arquivo está correto.").
- **Código de saída 1** — Nenhum output é gerado; o usuário pode corrigir o problema e executar novamente.

### Componentes visuais (Rich)

- **Painéis (Panel)** — Bordas arredondadas (`box.ROUNDED`), padding `(1, 2)` em todos os cards para respiro visual.
- **Tabelas (Table)** — Cabeçalhos em negrito; alinhamento e colunas ajustados (ex.: quantidade à direita no Top domínios).
- **Barra de progresso (Progress)** — TextColumn com emoji ⏳, BarColumn em azul/verde, TaskProgressColumn (ex.: 3/6).
- **Cores** — Azul (informação/destaque), verde (sucesso/estatísticas), vermelho (erro), cinza (neutro: arquivos, hash).

### Acessibilidade e legibilidade

- **Contraste** — Cores do Rich garantem texto legível no terminal (fundo padrão claro/escuro).
- **Hierarquia** — Títulos dos painéis com emoji + texto; conteúdo em linhas alinhadas.
- **Sem jargão** — Evita termos como "InvalidFileError", "encoding UTF-8" nas mensagens ao usuário; sugestões em linguagem natural.

---

## Relatório HTML — report.html

### Princípios de design

- **Estilo Apple-like** — Glassmorphism (backdrop-filter), gradientes suaves, bordas arredondadas, tipografia system (SF Pro / Helvetica Neue / Segoe UI).
- **Conteúdo** — Resumo (ocorrências, únicos, domínios), Top 5 domínios, lista de e-mails com filtros (busca, domínio, tipo), e-mails por domínio (expansão), card **Departamentos identificados** (por setor), recomendação para contato genérico (contato@/info@), análise de padrões, classificação por tipo, prefixos de risco (quando houver), rodapé com hash e versão.
- **Interatividade** — Ordenação por coluna (clique no cabeçalho), filtros em tempo real (busca, domínio, tipo), expansão/ocultação por domínio.

### Estrutura visual

- **Cabeçalho** — Gradiente (roxo/rosa), nome do arquivo, data/hora, hash; blocos com ocorrências, e-mails únicos e domínios.
- **Cards** — Fundo semitransparente, bordas arredondadas, sombra leve; hover com leve elevação.
- **Tabelas** — Cabeçalho com gradiente; linhas com hover; bordas arredondadas.
- **Rodapé** — Data de geração, hash SHA-256, versão e autoria.

### Responsividade

- **Media queries** — Ajuste de padding, tamanho de fonte e layout em telas menores (ex.: max-width 768px).
- **Grid flexível** — Colunas que se adaptam (auto-fit, minmax) para blocos de estatísticas e padrões.

---

## Consistência entre CLI e relatório

- **Emojis** — Usados na CLI; no HTML são usados ícones textuais/Unicode (📄, 📊, etc.) no cabeçalho e seções para manter identidade visual.
- **Cores** — CLI: azul, verde, vermelho, cinza; HTML: gradiente roxo/rosa, tons de azul/roxo para destaque, verde para sucesso.
- **Mensagens** — CLI: mensagens e sugestões em português, amigáveis; HTML: rótulos e títulos em português, mesma terminologia (ocorrências, e-mails únicos, domínios).

---

## Resumo

| Aspecto | CLI | Relatório HTML |
|---------|-----|-----------------|
| **Estilo** | Apple-like (painéis arredondados, padding, paleta) | Apple-like (glassmorphism, gradientes, tipografia system) |
| **Emojis** | Em todas as mensagens (Emoji Registry) | No cabeçalho e seções (identidade visual) |
| **Feedback** | Barra de progresso, cards de resultado, resumo executivo | Tabelas, filtros, ordenação, expansão por domínio |
| **Erro** | Card vermelho com título, mensagem e sugestão | N/A (erro interrompe antes da geração do HTML) |
| **Códigos de saída** | 0 = sucesso, 1 = erro | N/A |

---

## Referências

- **CLI (detalhes):** [CLI.md](CLI.md)
- **Saída e arquivos:** [OUTPUT.md](OUTPUT.md)
- **Tratamento de erros:** [TRATAMENTOS_DE_ERROS.md](TRATAMENTOS_DE_ERROS.md)
- **Funcionalidades:** [FUNCIONALIDADES.md](FUNCIONALIDADES.md)
