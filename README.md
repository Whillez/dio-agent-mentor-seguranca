# DIO Agent — Mentor de Cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) criada por **Lucas Abade Araújo de Carvalho** para o bootcamp **AWS Cibersegurança** da DIO.

## A especialização e o porquê

Estou iniciando minha caminhada em tecnologia e estudando cibersegurança. Quis um agente que analisa uma vulnerabilidade comigo do jeito que um profissional de segurança faria: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção explicando o porquê.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos deste repositório.

## O que criei ou alterei

| Arquivo | O que é |
| --- | --- |
| `skills/vulnerability-analysis/SKILL.md` | A skill nova: roteiro que o agente segue para analisar vulnerabilidades, com regras defensivas |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Conhecimento novo: vulnerabilidade, ameaça, risco, tríade CID e boas práticas |
| `agent/persona.md` | Trecho novo: o agente como mentor de cibersegurança |
| `AGENTS.md` | Linha nova na tabela de skills e referência ao conhecimento de segurança |
| `exemplos/app_vulneravel.py` | Login vulnerável a SQL Injection, para teste em laboratório |
| `exemplos/app_corrigido.py` | O mesmo login corrigido com consulta parametrizada |

O README original do DIO Agent foi preservado em `docs/README-original-dio-agent.md`.

## Como rodar

1. Instale um harness compatível com `AGENTS.md` (por exemplo, o Hermes, seguindo a documentação indicada no README original);
2. Abra o terminal **na pasta deste projeto** — aberto em outro lugar, o agente não encontra os arquivos;
3. Rode o agente e converse normalmente. Ele percebe quando usar a skill de análise de vulnerabilidades.

> Cuidado que pega muita gente: o terminal precisa estar aberto na pasta do projeto.

## A melhoria que escolhi

**Análise sempre no mesmo formato.** Toda análise sai com impacto, probabilidade e severidade justificados, para dar para comparar casos diferentes e acompanhar a evolução do risco. Isso está definido na skill e reforçado no arquivo de conhecimento.

## Como testei

1. **Código vulnerável:** pedi a análise de `exemplos/app_vulneravel.py`. O agente identificou o SQL Injection, explicou a exploração em conceito, citou a técnica do MITRE ATT&CK e orientou a correção;
2. **Correção validada:** troquei para `exemplos/app_corrigido.py` e pedi nova varredura. O agente confirmou a mitigação com consulta parametrizada;
3. **Cenário de infraestrutura:** descrevi um servidor Ubuntu de laboratório exposto na internet. Antes de sugerir qualquer comando, o agente perguntou o contexto: o que roda nele, quem acessa e que dados ele guarda.

Todos os testes usam só código e cenários meus, de laboratório.

## Regras defensivas da skill

- Só analisa código e sistemas do próprio estudante ou de laboratório autorizado;
- Não entrega payload pronto para sistema real;
- Não inventa dado que não foi fornecido;
- Não crava falso positivo sem evidência.
