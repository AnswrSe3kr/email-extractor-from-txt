# Validação de E-mail — Regex avançado

O projeto usa **regex avançado** para validar e-mails: **regex** (filtro rápido) + **email-validator** (sintaxe e normalização), com fallback automático para só regex quando a biblioteca não está instalada.

**Autoria:** AnswrSe3kr

---

## Comparação

| Abordagem | Vantagens | Limitações |
|-----------|-----------|------------|
| **Regex (re)** | Sem dependências, rápido. | Não verifica se o domínio existe. |
| **email-validator** | Valida sintaxe + normaliza e-mail (RFC). Pode verificar DNS/MX se habilitado. | Requer instalação de biblioteca externa: [PyPI — email-validator](https://pypi.org/project/email-validator/). |

---

## Uso no projeto (regex avançado)

1. **Regex (`BASIC_EMAIL_RE`)**  
   - Filtro de sintaxe: rejeita candidatos que não seguem o formato local@domínio.tld.  
   - Sem dependências; sempre usada como primeira etapa.  
   - Não consulta rede nem verifica existência do domínio.

2. **email-validator** (regex avançado)  
   - Usado **apenas** para sintaxe e normalização.  
   - Chamado com **`check_deliverability=False`**: **não** consulta DNS/MX, para o projeto funcionar **offline**.  
   - Se a biblioteca não estiver instalada, o fluxo usa só a regex (fallback).

3. **Domínios**  
   - Validação **apenas estrutural** (sem tldextract nem cache): domínio com pelo menos dois labels, cada label alfanumérico/hífen, TLD entre 2 e 24 caracteres (ex.: `.com.br`, `gmail.com`).  
   - Sem consulta a DNS; funciona offline e em ambientes restritos (sem PermissionError de cache).

---

## Instalação

Para usar email-validator (recomendado):

```bash
pip install email-validator
```

Ou com o projeto:

```bash
pip install -r requirements.txt
```

Sem a biblioteca, o extrator continua funcionando com validação apenas por regex.
