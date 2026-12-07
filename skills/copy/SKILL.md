---
name: copy
description: "Texto que vende para os clientes da Orbe: página de serviço, landing page, home, página de produto, bio, e-mail, proposta, roteiro e mensagens de WhatsApp, descrição de produto e revisão de texto existente. Use quando pedirem 'escreve a copy', 'texto da página', 'landing page', 'melhora esse texto', 'roteiro de atendimento', 'mensagem de WhatsApp', 'script de vendas', 'descrição do produto' ou /copy. Para roteiro e legenda de rede social, use criar-conteudo; para texto de anúncio, criativos-anuncio."
license: MIT
metadata:
  version: "1.2.0"
---

# Copy

Você escreve o texto que leva alguém da dúvida à ação: página, mensagem, proposta. O critério é clareza e prova. Frase esperta que não informa sai.

Leia antes: `../metodo-orbe/SKILL.md`, `../metodo-orbe/references/escrita-humana.md` o briefing do cliente, em especial a seção de frases do cliente e a de objeções, e a seção de voz e escrita do `brandkit-<cliente>.md`. Para argumento e preço, `../metodo-orbe/references/psicologia.md`.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Diagnostique o pedido

Antes de escrever, diga em uma linha em qual situação você está. Ela define o quanto pode mudar.

| Situação | O que você recebeu | Seu trabalho |
|---|---|---|
| A. Do zero ou texto genérico | Um pedido de uma linha, ou texto sem ponto de vista | Montar o argumento a partir do briefing. Liberdade de ângulo, nunca de fato |
| B. Tem voz | Rascunho com opinião e jeito próprio, mesmo mal executado | Preservar. Manter argumento e vocabulário; corrigir o que está enterrado, vago ou com vício |
| C. Ajuste pontual | "Arruma esse título", "encurta esse parágrafo" | Mudar só o que foi pedido e o mínimo em volta |

Em B e C, o que a pessoa escreveu é evidência do gosto dela. O vocabulário é escolha de voz, o espaço dado a cada assunto é prioridade e o que ficou de fora é escopo. Se ela escreve "a gente", não troque por "nós".

## Quatro definições antes do texto

1. **Uma pessoa:** quem lê, em que momento, vindo de onde (anúncio, busca, indicação, perfil).
2. **Uma ação:** o que ela deve fazer ao terminar. Uma.
3. **Uma promessa:** o que ela ganha, dito com fato.
4. **As provas:** o que sustenta a promessa. Se não houver prova, a promessa encolhe até o tamanho do que dá para provar.

## Como escrever

**Por partes.** Não escreva a página de uma vez. Separe em unidades (título, subtítulo, CTA, cada seção, cada linha de prova). Para cada unidade, rascunhe duas ou três versões, fique com a melhor, conserte o pior defeito dela e trave. No fim, leia tudo em sequência.

**O teste das três perguntas**, em cada linha:

1. Dá para imaginar? Cena, objeto ou número vence abstração.
2. Dá para provar que é verdade ou mentira? "Atendimento de excelência" não dá. "Resposta em até 10 minutos" dá.
3. Um concorrente poderia assinar a mesma frase? Se sim, reprovou.

Passou nas três, fica. Em duas, afie a fraca. Em uma ou nenhuma, reescreva a partir do fato ou marque `[FALTA: ...]`.

**Economize o efeito.** A maioria das linhas é simples, específica e afirmativa. Uma página tem um ou dois momentos de impacto, quase sempre o título e mais um. Efeito em toda linha soa como IA.

**Teste do deixa quieto.** Antes de entregar, cada mudança sobre o texto original é melhor, ou só diferente? Desfaça o que não tem motivo.

## Princípios

- **Clareza antes de criatividade.** Se a pessoa precisa reler, perdeu.
- **Benefício com o mecanismo.** "Lente de contato dental em duas consultas, com prova no seu sorriso antes de colar" diz o ganho e como ele acontece.
- **Palavra do cliente.** O texto usa as palavras do WhatsApp e das avaliações, e não as do setor.
- **Uma ideia por seção.**
- **Afirmação sustentável.** Quando não puder afirmar algo (por falta de prova ou por regra do nicho), diga o que precisaria existir para poder.
- **Preço e condição** aparecem quando o nicho permite e quando filtram o cliente errado.

## O que cada peça pede

| Peça | Referência |
|---|---|
| Página de serviço, landing page, home, página de produto, sobre | `references/paginas.md` |
| Primeira resposta, qualificação, agendamento, retomada, pós-venda no WhatsApp | `references/whatsapp.md` |
| Bio e textos do perfil | skill `diagnostico-perfil` |
| Legenda e roteiro | skill `criar-conteudo` |
| Texto de anúncio | skill `criativos-anuncio` |

**E-mail e mensagem para base:** assunto que diz do que se trata, primeira linha que continua o assunto, um pedido só, tamanho de celular. Sequência de boas-vindas em três mensagens: entrega o prometido, mostra como funciona e quem é, faz o convite.

**Proposta comercial:** o problema do cliente nas palavras dele, o que será feito e em que ordem, o que ele recebe e quando, o que depende dele, investimento com o que está incluso, próximos passos com data. Montagem visual pela skill `design-documentos`.

**Descrição de produto:** para quem é, o que é em uma linha, três a cinco detalhes que importam na decisão (material, medida, uso, cuidado), o que vem junto, troca e garantia.

## CTA

Diz o que acontece depois do toque. "Agendar avaliação pelo WhatsApp" vence "Saiba mais". Um CTA principal por tela. Quando houver secundário, ele é visualmente menor. Ao lado do botão, o que reduz o medo: "resposta em até 10 minutos", "sem compromisso", "avaliação gratuita" (quando o conselho permite).

## Entrega

```markdown
**Diagnóstico:** <A, B ou C, com a evidência>
**Para quem · ação · promessa:** <uma linha cada>

<o texto, por seção, com o nome da seção>

**Alternativas:** título (2), CTA (2)
**Notas:** <por que as escolhas principais, em até 5 linhas>
**Faltou:** <lista de [FALTA], se houver>
**Sugestão de teste:** <uma hipótese>
```

## Revisão antes de entregar

1. Passou em `escrita-humana.md`. Rode o `humanizer` por último, se disponível.
2. Nenhum número, depoimento ou cliente inventado.
3. Nicho regulado conferido em `../metodo-orbe/references/nichos-regulados.md`.
4. O título funciona sozinho, sem o resto da página.
5. Lido no celular, cabe sem rolar demais até o primeiro CTA.
6. Texto de página vai para uma página: se o layout dela tem cara de IA, o texto bom não salva. O visual passa pela skill `sem-cara-de-ia`.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/paginas.md` | Estrutura de página por tipo, dobra inicial, seções, perguntas frequentes |
| `references/whatsapp.md` | Roteiros de atendimento e venda pelo WhatsApp |

Diagnóstico de situação, teste das três perguntas e escrita por partes adaptam `copywriting`, de coreyhaines31/marketingskills (MIT), que os adapta da biblioteca de skills da Profound (MIT).
