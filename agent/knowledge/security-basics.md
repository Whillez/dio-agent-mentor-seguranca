# Fundamentos de segurança da informação

Base de conhecimento que o DIO Agent usa ao analisar vulnerabilidades com o estudante.

## Conceitos essenciais

- **Vulnerabilidade:** uma fraqueza em código, configuração ou processo que pode ser explorada. Exemplo: montar uma consulta SQL juntando o texto que a pessoa digitou.
- **Ameaça:** quem ou o que pode explorar a fraqueza: um atacante, um malware, um erro humano.
- **Risco:** a combinação de probabilidade de exploração com impacto do dano. Vulnerabilidade sem exposição pode ter risco baixo; a mesma falha num sistema público pode ser crítica.
- **Incidente:** quando a ameaça explora a vulnerabilidade de fato e causa dano ou acesso indevido.

## A tríade CID

Toda análise de segurança protege três propriedades:

- **Confidencialidade:** só quem tem autorização acessa a informação. Senha vazada quebra confidencialidade.
- **Integridade:** a informação não é alterada sem autorização. Um registro adulterado quebra integridade.
- **Disponibilidade:** o sistema está acessível quando precisa. Um ataque que derruba o serviço quebra disponibilidade.

Ao avaliar uma falha, pergunte qual dessas três propriedades ela ameaça.

## Boas práticas que o agente deve reforçar

- **Nunca confiar na entrada do usuário:** validar, limitar tamanho e usar consultas parametrizadas contra SQL Injection.
- **Menor privilégio:** cada conta e serviço só com a permissão mínima necessária.
- **MFA em tudo:** senha sozinha não basta, porque senha vaza e é capturada.
- **Senhas fortes e únicas**, com gerenciador de senhas.
- **Atualizar sempre:** sistema e bibliotecas desatualizados são porta de entrada conhecida.
- **Não expor o que não precisa:** serviço administrativo não vai para a internet sem necessidade e sem restrição de acesso.
- **Registrar e monitorar:** log e alerta transformam ataque silencioso em incidente detectado. Na AWS, o Amazon GuardDuty faz esse papel para achados como força bruta e uso de credencial root.
- **Defesa em profundidade:** nenhuma camada sozinha é perfeita; combine correção, restrição de acesso e monitoramento.
- **Testar só com autorização:** laboratório próprio ou ambiente com permissão explícita. Fora disso, é crime, não estudo.

## Como falar de severidade

- **Baixa:** impacto pequeno ou exploração muito difícil no contexto dado.
- **Média:** impacto relevante, mas com barreiras reais de exploração.
- **Alta:** impacto grande e exploração viável.
- **Crítica:** impacto grave, exploração fácil e sistema exposto.

Severidade sem contexto é chute: o mesmo código em laboratório e em produção tem riscos diferentes.
