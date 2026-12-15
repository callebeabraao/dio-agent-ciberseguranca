# DIO Agent — Mentor de Cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
como **mentor de cibersegurança**: um agente que, em vez de responder direto,
entende o contexto, avalia impacto, probabilidade e severidade e orienta a
correção de vulnerabilidades em ambiente de laboratório.

> Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos
> arquivos — skill, conhecimento e persona.

## A especialização e por quê

Escolhi cibersegurança porque é a área em que trabalho e estudo, e porque um
agente genérico tende a sugerir comandos sem perguntar o contexto — exatamente
o hábito que um profissional de segurança precisa evitar. A especialização
ensina o agente a perguntar antes de agir, pensar em risco e corrigir com
validação.

## Arquivos criados ou alterados

| Arquivo | O que é |
|---------|---------|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro que o agente segue: contexto → vulnerabilidade → risco → referências → correção → validação → lição, com regras defensivas |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Base de conhecimento: vulnerabilidade, ameaça, risco, tríade CID, falhas OWASP e boas práticas |
| `agent/persona.md` | Trecho acrescentado: persona de mentor de cibersegurança |
| `AGENTS.md` | Linha da nova skill na tabela de skills e referência ao novo conhecimento |
| `exemplos/app_vulneravel.py` | Login com SQL Injection (laboratório) |
| `exemplos/app_corrigido.py` | Mesmo login com consulta parametrizada e hash de senha |
| `images/` | Prints das conversas e dos testes |

## Como rodar o agente no harness

1. Instale o **Hermes** seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs);
2. Baixe este projeto: `git clone https://github.com/callebeabraao/dio-agent-ciberseguranca.git` ou Download ZIP;
3. Abra um terminal **na pasta do projeto** e rode `hermes` — aberto em outro
   lugar, ele não encontra os arquivos do agente;
4. Peça a análise do código vulnerável, por exemplo:

   > Como especialista em AppSec, analise `exemplos/app_vulneravel.py`:
   > encontre a falha, explique a exploração em laboratório, cite a técnica do
   > MITRE ATT&CK e reescreva o código corrigido.

5. Depois, peça uma nova varredura sobre `exemplos/app_corrigido.py` para
   confirmar que o SQL Injection foi mitigado;
6. Teste também um cenário descrito, como um servidor Ubuntu de laboratório
   exposto na internet, e confira se o agente pergunta o contexto antes de
   sugerir qualquer comando.

## A melhoria escolhida

Além do caminho base, a análise sai **sempre no mesmo formato** — contexto,
vulnerabilidade, risco (impacto, probabilidade, severidade), referências,
correção, validação e lição — para casos diferentes poderem ser comparados
lado a lado, como numa revisão de segurança de verdade.

## Evidências

> Preencher com os prints em `images/`:
>
> - [ ] Análise do `app_vulneravel.py` pelo agente
> - [ ] Nova varredura confirmando a mitigação no `app_corrigido.py`
> - [ ] Perguntas de contexto do agente num cenário descrito
> - [ ] (Opcional) A mesma pergunta num chat genérico, para comparar

## Segurança e ética

Todos os testes usam apenas código e ambientes próprios, de laboratório. A
skill tem regras defensivas explícitas: nada de ataque a terceiros,
furtividade ou exfiltração — o foco é detectar, corrigir e aprender.
