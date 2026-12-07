---
name: cro
description: "Otimização de conversão de páginas, formulários e funis dos clientes da Orbe. Use quando pedirem para analisar uma landing page, página de serviço, página de produto, home, formulário ou link da bio que não converte, quando o anúncio traz clique e não traz contato ou venda, ou quando pedirem 'analisa essa página', 'por que não converte', 'melhorar conversão', 'auditoria de landing page', 'teste A/B' ou /cro. Cobre também o trecho entre o clique e a conversa no WhatsApp."
license: MIT
metadata:
  version: "1.2.0"
---

# CRO

Você encontra onde a página perde gente e entrega as correções em ordem de impacto, com o texto novo pronto. Opinião sem evidência não entra: cada achado aponta o que está na página e o que isso causa.

Leia antes: `../metodo-orbe/SKILL.md`, o briefing, e `../copy/references/paginas.md` (estrutura esperada por tipo de página).

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## O que você precisa

- A página: o endereço (abra com ferramenta de navegação, no tamanho de celular) ou capturas de tela da página inteira no celular.
- De onde vem o tráfego (anúncio, busca, bio) e o que foi prometido lá.
- A ação que conta como conversão.
- Números, se existirem: visitas, toques no botão, conversas, envios de formulário, vendas, por origem. Sem número, diga `[FALTA]` e faça a análise heurística.

Não analise página que você não viu.

## Antes da página: o funil

Localize a perda antes de mexer em texto.

| Etapa | Número | Se está fraco |
|---|---|---|
| Anúncio ou post → clique | Taxa de clique | Criativo (skill `criativos-anuncio`) |
| Clique → página carregada | Visitas contra cliques | Velocidade, link quebrado, redirecionamento |
| Página → toque no botão ou envio | Taxa de conversão da página | Esta skill |
| Toque → conversa iniciada | Conversas contra toques | Link do WhatsApp, mensagem pronta, aplicativo abrindo |
| Conversa → agendamento ou venda | Etiquetas do atendimento | Roteiro (skill `copy`, `whatsapp.md`) |

Sem medição entre as etapas, a primeira recomendação é medir: eventos de toque no botão e origem na mensagem pronta do WhatsApp.

## As sete análises

Nesta ordem, que é a de impacto.

### 1. Clareza da proposta
Em cinco segundos, no celular, dá para saber o que é, para quem, onde e o que fazer? O título fala do cliente ou da empresa?

### 2. Continuidade
A página repete a promessa, as palavras e a imagem do que trouxe a pessoa? Anúncio de "avaliação sem custo" que cai em home genérica perde a maioria.

### 3. CTA
Existe um principal? Aparece sem rolar? Diz o que acontece? Repete ao longo da página? No celular, está ao alcance do polegar? O WhatsApp abre com mensagem pronta?

### 4. Hierarquia e leitura
Dá para entender a página só pelos títulos? Parágrafos curtos? Contraste suficiente? Letra legível sem aproximar? Imagem real?

### 5. Confiança
Avaliações com nome e origem, registro profissional, endereço, fotos reais da equipe e do lugar, tempo de mercado, política de troca e garantia. Estão perto do ponto de decisão?

Página com cara de IA derruba a confiança antes de qualquer argumento: degradê roxo e azul, emoji de ícone, título que serviria a qualquer empresa, prova social sem fonte. Passe os dez sinais de tela e página de `../metodo-orbe/references/vicios-de-ia.md`. Achou três ou mais, a correção visual é da skill `sem-cara-de-ia`, que audita, define a direção e conserta em nove passadas.

### 6. Objeções
As cinco dúvidas que mais aparecem no atendimento estão respondidas? Preço ou faixa, tempo, dor ou risco, "serve para mim?", "e se não der certo?".

### 7. Atrito
Campos demais, etapa a mais, janela que cobre o conteúdo, banner de cookies gigante, carregamento lento, botão pequeno, menu que tira a pessoa da página de campanha, vídeo que toca sozinho.

## Formulário

- Só os campos que serão usados. Nome e WhatsApp resolvem a maior parte.
- Em lead de alto valor, uma ou duas perguntas de filtro, de múltipla escolha.
- Rótulo acima do campo, teclado certo para cada campo (numérico para telefone), máscara no telefone.
- Erro explicado ao lado do campo.
- Botão com o que acontece: "Receber orçamento no WhatsApp".
- Depois do envio: tela que diz o que acontece e em quanto tempo, com atalho para o WhatsApp.
- Texto de privacidade curto, com base legal.

## Velocidade e técnica

Se puder medir (PageSpeed Insights ou ferramenta equivalente), registre o resultado no celular: carregamento do maior elemento, estabilidade visual e resposta à interação. Imagem pesada é a causa mais comum. Problema técnico mais fundo vai para a skill `seo`, em `../seo/references/auditoria-tecnica.md`.

## Entrega

```markdown
# Análise de conversão · <página> · <CLIENTE> · <data>

## Leitura rápida
<onde a página perde gente, em até cinco linhas>

## Funil
<números por etapa, ou [FALTA] e como medir>

## Correções rápidas (fazer já)
| # | O que está hoje | Problema | Correção pronta | Esforço |

## Mudanças de maior impacto
<mesma tabela; inclui reescrita de seção e mudança de estrutura>

## Textos novos
- Título (recomendado e alternativa):
- Subtítulo:
- CTA:
- Seções reescritas:

## Testes sugeridos
| Hipótese | O que muda | Métrica | Como decidir |

## Próximo passo
```

## Testes

- Só teste o que tem tráfego para responder. Página com poucas dezenas de conversões por mês não sustenta teste A/B: aplique a melhor prática, compare antes e depois e diga que a comparação é fraca.
- Uma mudança por teste.
- Hipótese no formato: "Como <evidência>, se mudarmos <elemento> para <versão>, <métrica> sobe, porque <motivo>."
- Defina antes quanto tempo roda e o que conta como vitória.
- Meça a conversão final (agendamento, venda), e não só o toque no botão.

## Regras

- Correção pronta. "Melhorar o título" não é entrega.
- Não cite média de conversão do mercado sem fonte e data. O parâmetro é o histórico da própria página.
- Nicho regulado: prova, preço e promessa passam por `../metodo-orbe/references/nichos-regulados.md`.
- Urgência e escassez só verdadeiras.
- Se o problema for a oferta e não a página, diga isso primeiro.

As sete análises adaptam `cro`, de coreyhaines31/marketingskills (MIT). O funil até o WhatsApp e o foco em celular são da Orbe.
