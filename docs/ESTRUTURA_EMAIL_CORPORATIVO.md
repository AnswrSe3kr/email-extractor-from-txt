# Estrutura de E-mail Corporativo (.com.br)

Referência para estrutura técnica, exemplos profissionais e melhores práticas de e-mails com domínio próprio (ex: `@empresa.com.br`).

**Autoria:** AnswrSe3kr

---

## 1. Estrutura do Endereço (Antes e Depois do @)

| Elemento | Descrição | Exemplo |
|----------|-----------|---------|
| **Local-part** (usuário) | Nome, setor ou função. Deve ser simples e fácil de lembrar. | `joao`, `financeiro`, `contato` |
| **@** | Símbolo separador. | — |
| **Domínio** (.com.br) | Identifica a empresa e o servidor. | `suaempresa.com.br` |

- **Local-part (parte local):** Nome da pessoa (ex: joao, j.silva), setor (ex: comercial, suporte) ou função (ex: contato). Deve ser conciso e memorável.
- **Domínio:** Identifica a empresa e o servidor de e-mail; essencial para credibilidade (ex: suaempresa.com.br).

---

## 2. Melhores Práticas e Padrões (Formatos)

Para e-mails corporativos, os formatos mais comuns são:

| Formato | Exemplo | Observação |
|---------|---------|------------|
| **Nome único** | nome@empresa.com.br (ex: joao@...) | Adequado quando a empresa adota esse padrão. |
| **Nome + Sobrenome** | nome.sobrenome@empresa.com.br (ex: joao.silva@...) | **Recomendado** para evitar duplicações e reforçar credibilidade. |
| **Inicial + Sobrenome** | j.sobrenome@empresa.com.br (ex: j.silva@...) | Formato compacto e profissional. |
| **Departamentos** | setor@empresa.com.br (ex: comercial@..., rh@...) | Ideal para caixas compartilhadas (comercial, financeiro, suporte). |
| **E-mail de contato geral** | contato@empresa.com.br ou info@... | Funcional, mas **genérico**; ver seção 5 para como melhorar a identificação dos departamentos. |

---

## 3. Melhores Práticas para Criar o Endereço

### Evite apelidos
- Utilize **nomes formais** para garantir credibilidade profissional.
- Ex.: preferir `carlos.silva@empresa.com.br` em vez de apelidos ou variações informais.

### Padronize
- Adote o **mesmo formato** para todos os colaboradores (ex: inicial do nome + sobrenome → `j.silva@`).
- Facilita memorização e consistência na comunicação.

### Seja conciso
- Mantenha a **parte local curta** e fácil de lembrar.
- Evite combinações longas ou com muitos números.

### Segurança e SPAM
- Evite e-mails **muito genéricos** (ex: `adm@`, `info@`, `contact@` isolados) para reduzir risco de SPAM e ataques.
- **Expandir a identificação:** use setores específicos em vez de genéricos — ex.: `financeiro@`, `suporte@`, `comercial@` em vez de apenas `contato@` ou `adm@`.

---

## 4. Setores Reconhecidos pelo Projeto

O Email Extractor identifica e classifica prefixos setoriais (departamentos) e individuais:

### Setoriais (departamentos / caixas compartilhadas)
- **Atendimento:** contato, contact, suporte, support, atendimento, sac, help, helpdesk
- **RH:** rh, admin, administrator, geral, office, dp
- **Comercial:** vendas, sales, comercial, marketing
- **Financeiro:** financeiro, cobranca, cobrança, contas, faturamento
- **Comunicação:** info, mail, email, noreply, no-reply, comunicacao
- **Fiscal:** nfe, nf, nf-e, fiscal, notafiscal, nota-fiscal
- **Operações:** juridico, ti, projeto, logistica, compras, qualidade, etc.

### Individuais (pessoa)
- **nome** — um único nome (ex: joao@)
- **nome.sobrenome** — nome e sobrenome com ponto (ex: ana.souza@)
- **inicial.sobrenome** — inicial e sobrenome (ex: j.silva@)
- **nome-sobrenome** — hífen (ex: maria-silva@)

### Prefixos genéricos de risco (evitar para segurança)
- E-mails **muito genéricos** (ex: `adm@`, `admin@`, `info@` sozinhos) são sinalizados na análise para revisão, pois atraem mais SPAM e são alvos comuns de phishing.

---

## 5. Como melhorar a análise e identificação dos departamentos

**Contato geral (contato@, info@):** E-mails como `contato@empresa.com.br` ou `info@empresa.com.br` são funcionais, mas **genéricos**. A análise identifica-os como "Atendimento" ou "Comunicação", porém não diferencia qual departamento atende cada demanda.

### Recomendações

1. **Use setores específicos em vez de só contato@ ou info@**
   - Em vez de: `contato@empresa.com.br` ou `info@empresa.com.br`
   - Prefira: `comercial@...`, `suporte@...`, `financeiro@...`, `rh@...`, `fiscal@...`
   - Assim o relatório **Departamentos identificados** passa a mostrar quantos e-mails são Comercial, quantos são Financeiro, etc., melhorando a rastreabilidade.

2. **Mantenha contato@ ou info@ apenas como redirecionamento**
   - Se precisar de um endereço genérico, use-o como alias que encaminha para os setores específicos (comercial, suporte, financeiro), e registre nos documentos os endereços por setor.

3. **Use o relatório do projeto**
   - O **report.html** inclui o card **Departamentos identificados**, que agrupa e-mails por setor (Atendimento, Comercial, Financeiro, Fiscal, RH, Comunicação, Operações, Individuais/Outros).
   - Quando houver e-mails de **contato genérico** (contato@, info@), o relatório exibe uma recomendação para usar setores específicos e melhora a identificação dos departamentos.

---

## 6. Uso no Email Extractor

O projeto reconhece e classifica prefixos conforme estas práticas:

- **Padrões individuais:** `nome`, `nome.sobrenome`, `inicial.sobrenome`, `nome-sobrenome`
- **Departamentos:** agrupamento por setor (Atendimento, Comercial, Financeiro, Fiscal, RH, Comunicação, Operações)
- **Relatório HTML:** card **Departamentos identificados** (quantidade por setor) e alerta para contato genérico (contato@, info@) com sugestão de setores específicos.

---

## 7. Registro e Infraestrutura

1. **Registro** — O domínio `.com.br` deve ser registrado no [Registro.br](https://registro.br).
2. **Hospedagem/Provedor** — Google Workspace, Microsoft 365, Locaweb, KingHost, etc., para configurar as contas de e-mail.
3. **Configuração (DNS)** — Aponte os registros **MX** do domínio para o provedor de e-mail escolhido.
