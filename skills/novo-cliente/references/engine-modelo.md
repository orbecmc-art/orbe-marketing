# Engine do cliente: o arquivo `engine-<cliente>.md`

> Verificado em 22/12/2026 · v1.0 · volatilidade: baixa

A engine diz para onde a conta vai. É o primeiro arquivo que toda skill lê no projeto do cliente, antes do briefing e do brandkit.

| Arquivo | Guarda | Muda quando |
|---|---|---|
| `briefing-<cliente>.md` | Fatos do negócio: oferta, preço, público, operação | O fato muda |
| `brandkit-<cliente>.md` | Marca: cores, fontes, logo, voz | O cliente aprova mudança de identidade |
| `engine-<cliente>.md` | Objetivo, estratégia, achados da auditoria, decisões e o que está em teste | A equipe decide algo |

Fica em `.md` porque quem lê são as skills. O que o cliente vê sai em HTML, pela regra de `../../metodo-orbe/references/formatos-de-entrega.md`.

## Quem define o objetivo

O responsável da conta na Orbe. A skill propõe e a pessoa decide, em caixa. A caixa pronta é a "Engine" de `../../metodo-orbe/references/perguntas-em-caixa.md`.

1. Com auditoria e briefing na mão, escreva até três objetivos possíveis. Cada um com o número, o prazo e a razão em uma linha.
2. Abra a caixa. A recomendada vai primeiro.
3. Registre o escolhido com o nome de quem decidiu e a data.

Sem resposta, a engine sai com `[FALTA: objetivo, a definir pelo responsável da conta]` na seção 1. Suposição não entra aqui. É o único campo da entrada em que a skill não assume o mais provável, porque todas as outras vão trabalhar em cima dele.

## Como preencher

- **Curta.** Até duas páginas. Se cresceu, o que é fato volta para o briefing e o que venceu sai.
- **Decisão com data e dono.** "Priorizar Reels de oficina" não serve. "22/12: 4 dos 8 Reels do mês saem da oficina, porque rendem 4 vezes a mediana. Decidiu: <nome>" serve.
- **O que não fazer vale tanto quanto o que fazer.** É o que impede uma skill de reabrir assunto encerrado.
- **Achado de auditoria entra resumido.** Uma linha cada, só os que mudam o trabalho. O resto fica no HTML.
- **Dado sensível fica fora.** Contrato, faturamento e assunto pessoal dos donos não entram.

## Modelo

```markdown
# Engine · <Cliente>

Versão <1.0> · <DD/MM/AAAA> · Responsável da conta: <nome>
Ler antes de qualquer tarefa. Em conflito com o briefing sobre prioridade, vale este arquivo.

## 1. Objetivo
- Objetivo: <verbo, número e prazo>
- Por que este: <uma linha>
- Definido por: <nome>, em <data>
- Como medimos: <métrica> · Hoje: <número e data, ou [FALTA]> · Meta: <número>
- O que não conta como resultado: <curtida, lead sem perfil...>

## 2. Estratégia em cinco linhas
- Para quem:
- Com qual oferta:
- Qual argumento ganha do concorrente:
- Por qual caminho a pessoa compra: <conteúdo, perfil, WhatsApp, visita>
- O que decide o jogo nos próximos 90 dias:

## 3. O que a auditoria mostrou
Fonte: `auditoria-<cliente>.html`, de <data>
- Manter: <o que já funciona, com número>
- Corrigir: <na ordem, com situação: a fazer, feito em DD/MM>
- Espaço livre no mercado: <o que nenhum concorrente ocupa>
- Formatos que rendem sem verba: <formato e quantas vezes a mediana>
- Referências para adaptar: <peça, link, estrutura>
- Sem verificar: <o que falta e quem consegue>

## 4. Prioridades do trimestre
| # | Frente | O que | Métrica | Skill | Situação |
|---|---|---|---|---|---|

## 5. Não fazer
- <o que já foi tentado e não deu, com o dado>
- <o que o cliente vetou>

## 6. Em teste
| Início | Hipótese | Métrica | Encerra em | Resultado |
|---|---|---|---|---|

## 7. Registro de decisões
| Data | Decisão | Motivo | Quem decidiu |
|---|---|---|---|
```

## Quem atualiza

| Momento | O que muda na engine |
|---|---|
| Entrada do cliente | A `novo-cliente` cria |
| Auditoria apresentada | Seção 3 e as prioridades |
| Kickoff | Objetivo confirmado, vetos e decisões |
| Relatório do mês | Número de hoje, testes encerrados e prioridades do próximo mês |
| Teste encerrado | Resultado, e o que não funcionou desce para "Não fazer" |

Mudança de objetivo passa sempre por caixa. Situação e resultado a skill atualiza direto, e avisa em uma linha.

No claude.ai, o arquivo do conhecimento do projeto não é editado pela conversa. Entregue a versão nova inteira, com o mesmo nome, e peça para trocar a antiga.

## Projeto que já existe sem engine

Monte a partir do briefing, do que está registrado no projeto e da última auditoria. Abra a caixa do objetivo. Não é preciso refazer a entrada.
