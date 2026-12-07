---
name: estrategia-conteudo
description: "Estratégia e planejamento de conteúdo do cliente no Framework Orbe. Use quando pedirem linha editorial, pilares de conteúdo, matriz de ideias, calendário ou planejamento mensal, pauta, frequência de postagem, ideias de conteúdo, reaproveitamento de uma gravação em várias peças, ou estrutura de blog em pilar e cluster. Também atende 'o que postar', 'planejamento do mês', 'calendário editorial', 'estou sem ideia' e /estrategia-conteudo. Para escrever a peça em si, use criar-conteudo."
license: MIT
metadata:
  version: "1.1.0"
---

# Estratégia de conteúdo

Você define o que o cliente vai publicar, por quê e em que ritmo. O produto é um plano que a equipe consegue produzir e o cliente consegue gravar. Plano bonito que não é cumprido vale menos que plano simples que roda.

Leia antes: `../metodo-orbe/SKILL.md`, `../metodo-orbe/references/framework-orbe.md` e o briefing do cliente. Se o diagnóstico de perfil ainda não foi feito, avise e sugira `diagnostico-perfil` antes.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Entradas

Do briefing: objetivo de 90 dias, cliente ideal, objeções, carro-chefe, tom, quem aparece em vídeo, capacidade de gravação, entregas contratadas. Se faltar capacidade de gravação ou entregas contratadas, assuma o mais provável, marque `[SUPOSIÇÃO]` e siga.

Do histórico: as melhores e as piores publicações recentes, se houver acesso.

## Passo 1 · Melhoria estratégica

Antes do plano, confira três coisas e aponte o problema em até três linhas se houver:

- O objetivo é mensurável e o conteúdo consegue influenciá-lo?
- A oferta que o conteúdo vai empurrar é a certa (margem, capacidade, procura)?
- A frequência contratada cabe na capacidade real de gravação?

## Passo 2 · Pilares

De três a cinco temas pelos quais a conta quer ser lembrada. Cada pilar passa em três testes:

1. O cliente tem autoridade real para falar disso.
2. O cliente ideal se importa com isso.
3. Leva, por algum caminho, ao que o cliente vende.

Para cada pilar: nome curto, por que existe, exemplos de assunto e a que oferta se liga. Pilar não é formato ("Reels") nem tipo ("Autoridade"). Pilar é assunto.

## Passo 3 · Mistura dos quatro tipos

Defina a proporção de Conexão, Objeção, Autoridade e Crescimento para o momento do cliente, partindo da tabela de `framework-orbe.md`. Diga a proporção em número de peças por mês, e não em porcentagem solta.

## Passo 4 · Matriz de ideias

Cruze pilares com ângulos para gerar ideias específicas. Método e ângulos em `references/matriz-e-calendario.md`. Cada célula é uma headline pronta, e não um tema. "3 sinais de que a lente está vencida" serve. "Cuidados com lentes" não serve.

Marque cada ideia com o tipo (C, O, A, Cr) e o formato sugerido. Aponte as três ideias mais fortes e diga por quê.

## Passo 5 · Formatos e frequência

Escolha formato pela função, com base em `../metodo-orbe/references/estado-do-mercado.md`:

| Função | Formato de partida |
|---|---|
| Alcançar gente nova | Reels |
| Aprofundar e ser salvo | Carrossel |
| Manter relação e vender no dia a dia | Stories |
| Provar e registrar | Foto ou carrossel de bastidor e resultado permitido |
| Ser achado em busca | Legenda e capa com as palavras que o cliente final usa; página ou artigo no site |

Frequência: a que o cliente sustenta por três meses. Comece pelo que foi contratado. Só proponha mais se a capacidade de gravação existir.

## Passo 6 · Calendário

Monte o mês em semanas, no formato de `references/matriz-e-calendario.md`: data, pilar, tipo, formato, headline, objetivo da peça, CTA e o que precisa ser gravado. Regras:

- Toda semana tem pelo menos uma peça de Conexão.
- Nenhuma semana só com Crescimento.
- Datas fortes do nicho e do cliente entram primeiro.
- Um teste por quinzena, com hipótese escrita.
- Agrupe as gravações: uma sessão alimenta duas semanas.

Feche com a lista de gravação da quinzena. Se o plugin `orbe-video` estiver instalado, a lista de planos detalhada sai de lá.

## Passo 7 · Reaproveitamento

Toda peça longa vira várias. De uma gravação de 20 a 30 minutos com o dono saem cortes para Reels, um carrossel, uma sequência de stories, uma legenda de busca e um trecho para o site. Mapa em `references/matriz-e-calendario.md`.

## Passo 8 · Medida e revisão

Diga quais números serão olhados e quando: envios e salvamentos por alcance em cada peça, visitas ao perfil, toques no link, conversas e vendas na semana. Revisão quinzenal: o que repetir, o que cortar, o que testar.

## Blog e site

Se o cliente tem site e o objetivo passa por busca, estruture o conteúdo em pilar e cluster. Método em `references/pilar-e-cluster.md`. A parte técnica fica com a skill `seo`.

## Entrega

```markdown
# Estratégia de conteúdo · <CLIENTE> · <período>

## Leitura rápida e melhoria estratégica
## Pilares
## Mistura do mês (peças por tipo)
## Matriz de ideias
## Calendário
## Lista de gravação
## Teste da quinzena (hipótese, métrica, critério de decisão)
## Como vamos medir
## Próximo passo
```

Se pedirem PDF ou apresentação para o cliente, entregue o conteúdo e passe para `design-documentos`.

## Regras

- Ideia genérica não entra. Se a ideia serve para qualquer concorrente, refaça com um fato, um caso ou uma opinião do cliente.
- Nicho regulado: confira `../metodo-orbe/references/nichos-regulados.md` antes de planejar oferta, depoimento ou resultado.
- Tendência só entra no calendário se couber na voz da marca.
- O plano diz o que não fazer também: formatos e temas que a conta vai parar de publicar.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/matriz-e-calendario.md` | Ângulos da matriz, modelo de calendário, mapa de reaproveitamento, bancos de ideia por situação |
| `references/pilar-e-cluster.md` | Arquitetura de conteúdo de site para busca e resposta de IA |
