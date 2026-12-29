# GuardiAI — DIO Agent mentor de cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
como **GuardiAI**, um mentor de cibersegurança e análise de vulnerabilidades.
Em vez de responder direto, ele entende o contexto, avalia impacto,
probabilidade e severidade e orienta a correção em ambiente de laboratório.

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
| `agent/persona.md` | Trecho acrescentado: persona do GuardiAI, mentor de cibersegurança |
| `AGENTS.md` | Linha da nova skill na tabela de skills e referência ao novo conhecimento |
| `exemplos/app_vulneravel.py` | Login com SQL Injection, somente para laboratório |
| `exemplos/app_corrigido.py` | Mesmo login com consulta parametrizada e hash de senha |
| `exemplos/README.md` | Como interpretar o antes/depois dos exemplos |
| `docs/evidencias.md` | Roteiro reproduzível para gerar os prints no Hermes |
| `images/` | Prints reais das conversas e dos testes |

## Como rodar o agente no harness

1. Instale o **Hermes** seguindo a
   [documentação oficial](https://hermes-agent.nousresearch.com/docs);
2. Baixe este projeto:

   ```powershell
   git clone https://github.com/callebeabraao/dio-agent-ciberseguranca.git
   cd dio-agent-ciberseguranca
   ```

3. Abra o terminal **na pasta do projeto** e rode `hermes` — aberto em outro
   lugar, ele não encontra os arquivos do agente;
4. Siga os pedidos prontos em [`docs/evidencias.md`](docs/evidencias.md):
   análise do código vulnerável, nova varredura no código corrigido e cenário
   de servidor Ubuntu de laboratório.

## A melhoria escolhida

Além do caminho base, a análise sai **sempre no mesmo formato** — contexto,
vulnerabilidade, risco (impacto, probabilidade, severidade), referências,
correção, validação e lição — para casos diferentes poderem ser comparados
lado a lado, como numa revisão de segurança de verdade.

## Evidências

Os prints abaixo devem vir da execução real do Hermes na máquina do autor.
Eles ainda serão adicionados à pasta `images/`; nenhum resultado foi
fabricado para preencher esta seção.

| Arquivo esperado | O que deve mostrar | Status |
|------------------|--------------------|--------|
| `images/01-analise-app-vulneravel.png` | Análise do `app_vulneravel.py`, com falha, risco, referências e correção | Pendente de execução local |
| `images/02-varredura-app-corrigido.png` | Nova varredura confirmando a mitigação no `app_corrigido.py` | Pendente de execução local |
| `images/03-perguntas-contexto-servidor-ubuntu.png` | Perguntas de contexto antes de sugerir comandos | Pendente de execução local |
| `images/04-comparacao-chat-generico.png` | Comparação opcional com um chat genérico | Opcional |

O passo a passo completo está em
[`docs/evidencias.md`](docs/evidencias.md).

## Segurança e ética

Todos os testes usam apenas código e ambientes próprios, de laboratório. A
skill tem regras defensivas explícitas: nada de ataque a terceiros,
furtividade ou exfiltração — o foco é detectar, corrigir e aprender.
