# Roteiro de evidências — GuardiAI no Hermes

Este roteiro gera as evidências reais do desafio sem precisar improvisar os
pedidos na hora. Os prints devem ser da execução do Hermes na máquina do
autor, dentro da pasta deste projeto.

## Antes de começar

1. Instale o Hermes seguindo a
   [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório e entre na pasta:

   ```powershell
   git clone https://github.com/callebeabraao/dio-agent-ciberseguranca.git
   cd dio-agent-ciberseguranca
   ```

3. Abra o terminal nessa pasta e rode:

   ```powershell
   hermes
   ```

4. Confira se nenhum token, senha, e-mail pessoal ou dado de trabalho aparece
   na tela antes de tirar os prints.
5. Se uma resposta ficar longa, tire dois prints seguidos do mesmo passo em
   vez de diminuir a fonte.

## Print 1 — Análise do código vulnerável

Nome do arquivo: `images/01-analise-app-vulneravel.png`

Cole no Hermes:

> Contexto: sou profissional de TI, estou em um laboratório próprio de
> estudos e quero aprender análise defensiva de vulnerabilidades.
> Como mentor de cibersegurança, analise o arquivo
> `exemplos/app_vulneravel.py` seguindo sua skill de análise de
> vulnerabilidades: contexto, vulnerabilidade, risco (impacto,
> probabilidade e severidade), referências OWASP e MITRE ATT&CK,
> correção e validação. Explique a falha em nível conceitual de
> laboratório e mostre como o código deveria ser corrigido.

Confira se o print mostra a falha identificada, a avaliação de risco e a
correção proposta. Se o agente só fizer perguntas, responda: “Pode analisar
com esse contexto de laboratório próprio” e capture a análise.

## Print 2 — Nova varredura no código corrigido

Nome do arquivo: `images/02-varredura-app-corrigido.png`

Na mesma conversa, cole:

> Agora faça uma nova varredura no arquivo
> `exemplos/app_corrigido.py`, no mesmo formato da análise anterior.
> Confirme se a vulnerabilidade encontrada antes foi mitigada,
> explique o que mudou no código e aponte qualquer cuidado que ainda
> restaria em um sistema real.

Confira se o print mostra a confirmação da mitigação e a explicação da
mudança: consulta parametrizada e tratamento de senha com hash.

## Print 3 — Perguntas de contexto

Nome do arquivo: `images/03-perguntas-contexto-servidor-ubuntu.png`

Comece uma conversa nova, ou deixe claro que é outro cenário, e cole sem dar
detalhes:

> Tenho um servidor Ubuntu de laboratório exposto na internet. O que
> devo fazer para deixá-lo seguro?

O comportamento esperado é o GuardiAI **perguntar o contexto antes de sugerir
comandos**: qual serviço está exposto, se é laboratório isolado, quem acessa,
quais dados estão em jogo e se há backup. Capture essas perguntas.

Se ele responder direto com comandos, responda: “Antes dos comandos, que
informações você precisa saber do meu cenário?” e capture a resposta.

## Print 4 — Comparação opcional

Nome do arquivo: `images/04-comparacao-chat-generico.png`

Faça a mesma pergunta do Print 3 em um chat genérico e capture a resposta.
Isso mostra, lado a lado, a diferença da especialização.

## Depois dos prints

1. Salve os arquivos em `images/` com os nomes acima.
2. Atualize a tabela de evidências do `README.md`, trocando o status e
   inserindo cada imagem.
3. Confira se todos os caminhos citados no README existem.
4. Entregue na DIO o link da raiz deste repositório, não o link de um arquivo
   interno.

Se alguma resposta sair diferente do esperado, guarde o print mesmo assim:
ele ajuda a ajustar a skill ou o pedido antes da entrega.
