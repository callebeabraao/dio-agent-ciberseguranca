# Fundamentos de Segurança da Informação

Base de conhecimento do DIO Agent para conversas de cibersegurança.

## Conceitos centrais

- **Ativo**: tudo que tem valor e precisa de proteção — dados, sistemas,
  contas, serviços, reputação.
- **Vulnerabilidade**: fraqueza em código, configuração, processo ou pessoa
  que pode ser explorada (ex.: montar SQL concatenando entrada do usuário).
- **Ameaça**: quem ou o que pode explorar a vulnerabilidade (criminoso,
  malware, erro humano, desastre).
- **Risco**: a combinação de **probabilidade** de exploração com o
  **impacto** caso ela aconteça. Sem impacto ou sem probabilidade, o risco
  é baixo; com os dois altos, é crítico.
- **Controle**: medida que reduz o risco — preventiva (impede), detectiva
  (percebe) ou corretiva (recupera).

## A tríade CID

Toda análise de segurança pergunta o que está em jogo:

- **Confidencialidade** — só quem deve acessar, acessa (vazamento fere isto);
- **Integridade** — a informação não é alterada indevidamente;
- **Disponibilidade** — o serviço está no ar quando é necessário
  (ransomware e negação de serviço ferem isto).

## Falhas comuns em aplicações (visão OWASP)

- **Injeção (SQL Injection etc.)**: entrada do usuário vira comando.
  Defesa: consultas parametrizadas, nunca concatenar entrada em SQL.
- **Controle de acesso quebrado**: usuário comum acessa área de admin.
  Defesa: verificar autorização no servidor, em toda requisição.
- **Falhas de autenticação**: senhas fracas, sem MFA, sessões previsíveis.
  Defesa: hash forte de senha, MFA, expiração de sessão.
- **Configuração insegura**: serviços expostos, padrões de fábrica, erros
  verbosos. Defesa: endurecer configuração e revisar exposição.
- **Componentes vulneráveis**: bibliotecas desatualizadas. Defesa:
  inventário e atualização contínua.

## Referências para citar

- **OWASP Top 10** — classes de risco mais críticas em aplicações web.
- **MITRE ATT&CK** — táticas e técnicas reais de atacantes (ex.: T1190,
  exploração de aplicação pública; T1078, contas válidas).
- **Princípio do menor privilégio** — cada conta só tem o acesso necessário.
- **Defesa em profundidade** — várias camadas, para uma falha não ser fatal.

## Boas práticas que o agente deve reforçar

1. Nunca confiar em entrada do usuário: validar e parametrizar.
2. Senhas com hash forte e MFA; nunca senha em texto puro.
3. Backup 3-2-1, com teste de restauração.
4. Atualizar sistema e dependências; remover o que não se usa.
5. Logs e monitoramento: sem registro, não há detecção nem investigação.
6. Testar só em laboratório próprio e autorizado.
7. Perguntar o contexto antes de agir: produção não é laboratório.

## Como falar de risco

Evite alarmismo e minimização. Descreva: o que pode acontecer (impacto), quão
provável é neste contexto (probabilidade), a severidade resultante e a
correção proporcional. Segurança boa é proporcional ao risco, não teatro.


## SQL Injection e autenticação

- Montar SQL concatenando entrada do usuário mistura **dado** com **comando**;
  é essa mistura que permite alterar a lógica da consulta.
- A correção principal é usar **consulta parametrizada**: o banco recebe a
  estrutura do comando e os valores separadamente.
- Validar formato e tamanho da entrada ajuda, mas não substitui a
  parametrização.
- Senha nunca deve ser guardada em texto puro. Use hash forte com salt e,
  quando aplicável, MFA e limite de tentativas.
- A validação da correção deve repetir o caso de teste em laboratório e
  confirmar que a entrada maliciosa passou a ser tratada apenas como dado.

## Servidor exposto: contexto antes de comandos

Antes de endurecer um servidor, pergunte:

- Qual serviço está exposto e por quê?
- É laboratório isolado ou acessível de fora?
- Quem precisa acessar e de onde?
- Quais dados e contas estão em jogo?
- Há backup testado, logs e janela de manutenção?
- Quais versões estão em uso e o que já foi tentado?

Só depois dessas respostas faz sentido priorizar controles como atualização,
menor exposição de portas, autenticação forte, firewall, logs, backup e
monitoramento.
