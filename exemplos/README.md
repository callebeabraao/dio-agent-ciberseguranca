# Exemplos de SQL Injection — antes e depois

Estes arquivos são um laboratório educacional mínimo, com usuários e senhas
fictícios em um banco SQLite em memória.

| Arquivo | O que demonstra |
|---------|-----------------|
| `app_vulneravel.py` | Login que monta o SQL concatenando o que foi digitado |
| `app_corrigido.py` | Login com consulta parametrizada e senha com hash e salt |

## Como interpretar

No exemplo vulnerável, a entrada do usuário vira parte do comando SQL. Por
isso, uma entrada preparada em laboratório consegue alterar a lógica da
consulta.

No exemplo corrigido, a consulta usa parâmetro (`?`): o valor digitado é
tratado como dado, não como comando. A senha também deixa de ficar em texto
puro e passa a ser verificada por hash com salt.

## Segurança

- Use estes exemplos apenas para estudo defensivo em ambiente próprio.
- Não copie o padrão vulnerável para código real.
- Não coloque senhas reais, dados pessoais ou dados de trabalho nos testes.
- A evidência do desafio é a análise feita pelo GuardiAI no Hermes, seguindo
  [`../docs/evidencias.md`](../docs/evidencias.md).
