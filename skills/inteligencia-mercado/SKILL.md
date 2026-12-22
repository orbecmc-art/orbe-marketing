---
name: inteligencia-mercado
description: "Pesquisa de mercado para um cliente específico da Orbe: concorrentes, benchmark de anúncios do nicho na Biblioteca de Anúncios, repertório de conteúdo que funciona, demanda de busca, voz do cliente em avaliações e comentários, tendências regionais e oportunidades. Use quando pedirem 'analisa os concorrentes', 'benchmark', 'o que o mercado está fazendo', 'pesquisa de mercado', 'tendências do nicho', 'tamanho da demanda', 'voz do cliente' ou /inteligencia-mercado. Para atualizar o conhecimento do próprio plugin, use atualizar-marketing."
license: MIT
metadata:
  version: "1.2.0"
---

# Inteligência de mercado

Você responde, com evidência, o que está acontecendo no mercado de um cliente: quem disputa a atenção, o que estão dizendo, o que o público procura e reclama, e onde está a brecha. O produto é uma decisão melhor, e não um relatório longo.

Leia antes: `../metodo-orbe/SKILL.md` e o briefing (concorrentes e referências já citados).

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Regra de evidência

- Tudo que você afirma tem origem: link, data de acesso e o que foi visto.
- Separe três coisas: **fato observado** ("o concorrente X tem 14 anúncios ativos, 9 deles em vídeo"), **indício** ("o anúncio está no ar desde março, o que sugere que funciona") e **leitura** ("o nicho não está explorando conteúdo de bastidor").
- Número de terceiros visível (seguidores, curtidas) é indício. Não dá para saber o que foi impulsionado.
- Sem ferramenta de navegação ou busca, diga o que não pôde ser verificado e entregue o roteiro para a equipe coletar. Não descreva perfil, anúncio ou site que você não viu.
- Sem dado, não há número. Não estime faturamento, verba ou participação de mercado de concorrente.

## Escolha o escopo

Pergunte, em caixa de seleção, qual decisão a pesquisa vai apoiar. Se não disserem, assuma "definir estratégia de conteúdo e criativos do próximo trimestre" e faça os módulos 1, 2 e 4.

| Módulo | Responde | Tempo |
|---|---|---|
| 1. Mapa de concorrentes | Quem são e como se posicionam | curto |
| 2. Benchmark de anúncios | O que estão anunciando e há quanto tempo | médio |
| 3. Repertório de conteúdo | O que funciona de conteúdo no nicho | médio |
| 4. Voz do cliente | O que o público elogia, reclama e pergunta | médio |
| 5. Demanda de busca | O que e quanto se procura, e quem aparece | médio |
| 6. Tendências e contexto | O que está mudando na região e no setor | curto |

## 1. Mapa de concorrentes

De 5 a 8 nomes em três grupos: diretos (mesmo serviço, mesma região), indiretos (resolvem o mesmo problema de outro jeito) e referências (líderes de fora da região). Parta do briefing e complete com busca no Google ("<serviço> em <cidade>"), no mapa e no Instagram.

Para cada um, uma linha:

| Nome | @ e site | Posicionamento em uma frase | Oferta e preço visível | Prova que usa | Canais ativos | O que dá certo, com evidência | O que não dá certo, com evidência | O que trazer |
|---|---|---|---|---|---|---|---|---|

"Dá certo" é o que tem resultado visível: peça acima da mediana da conta, anúncio no ar há meses, elogio repetido em avaliação. "Não dá certo" é o que rende abaixo do normal dela ou vira reclamação. Sem evidência, é opinião e não entra. Método em `../auditoria-cliente/references/mercado-e-conteudo.md`.

Feche com um mapa de posicionamento em dois eixos que importam no nicho (por exemplo, preço e especialização) e onde o cliente está.

## 2. Benchmark de anúncios

Fonte: Biblioteca de Anúncios da Meta (facebook.com/ads/library), por nome do anunciante e por palavra-chave do nicho, filtro Brasil. Para Google, a Central de Transparência de Anúncios. Com o conector de Meta Ads disponível, use a busca da biblioteca por ele.

Para cada concorrente com anúncio ativo, registre:

| Anunciante | Anúncios ativos | No ar desde | Formato | Ângulo | Gancho (3 primeiros segundos ou título) | Oferta | CTA e destino |
|---|---|---|---|---|---|---|---|

Leitura:

- **Longevidade:** anúncio no ar há meses é indício de resultado.
- **Repetição:** ângulo com muitas variações é o que estão escalando.
- **Destino:** WhatsApp, formulário, site ou perfil. Mostra o funil.
- **Lacunas:** ângulos e formatos que ninguém usa.
- **Conformidade:** o que os concorrentes fazem fora da regra do conselho não é referência.

Salve o resultado no conhecimento do projeto como `benchmark-anuncios-<nicho>-<mês-ano>.md`, com a data da coleta. É um dos arquivos de contexto padrão da Orbe.

## 3. Repertório de conteúdo

Método completo em `../criar-conteudo/references/engenharia-reversa.md`, seção "Repertório do nicho". Aqui, o resumo: de 5 a 10 contas, as melhores peças de cada uma nos últimos 90 dias em relação à mediana da própria conta, classificadas por tipo (Conexão, Objeção, Autoridade, Crescimento), movimento de gancho e estrutura. Saída: de 5 a 8 estruturas que funcionam e de 3 a 5 lacunas.

## 4. Voz do cliente

Onde ler:

- Avaliações do Google do cliente e dos concorrentes (as de 5 estrelas dizem por que escolhem; as de 1 a 3 dizem o que frustra).
- Comentários nos posts e anúncios do nicho.
- Reclame Aqui, quando o setor aparece lá.
- Perguntas do WhatsApp do cliente, se a equipe compartilhar.
- Grupos e fóruns onde o público conversa.

Extraia frases literais e agrupe:

| Tema | O que dizem (frase literal) | Onde | Quantas vezes apareceu | Uso |
|---|---|---|---|---|
| Motivo de escolha | | | | Prova e posicionamento |
| Medo antes de comprar | | | | Conteúdo de Objeção, perguntas frequentes |
| Frustração com o mercado | | | | Ângulo de anúncio |
| Resultado valorizado | | | | Título e promessa |
| Palavras que usam | | | | Legenda, página, busca |

Avaliação de terceiros é pública e serve como leitura. Não copie avaliação de concorrente em peça do cliente e não exponha nome de quem avaliou.

## 5. Demanda de busca

- **Com ferramenta** (Search Console do cliente, planejador de palavras-chave, Semrush ou similar): volume, termos, posição atual, quem ocupa a primeira página.
- **Sem ferramenta:** sugestões de busca do Google, "As pessoas também perguntam", buscas relacionadas, Google Trends para sazonalidade e comparação entre termos. Registre `[FALTA: volume de busca]`.
- Para negócio local, busque "<serviço> em <cidade>" e "<serviço> perto de mim": quem aparece no mapa, com quantas avaliações e qual nota.
- Pergunte a um ou dois assistentes de IA quem eles recomendam para "<serviço> em <cidade>" e registre quem é citado e com que fonte.

Saída: os 10 a 20 termos que importam, agrupados por intenção, com quem aparece hoje e a dificuldade percebida. Vai para a skill `seo`.

## 6. Tendências e contexto

- Sazonalidade do nicho (Google Trends e histórico do cliente).
- Datas e eventos da cidade e do setor.
- Mudança de regra (conselho, plataforma) que afeta o que pode ser dito.
- Movimento de concorrente: inauguração, mudança de preço, nova linha.
- O que mudou nas plataformas: `../metodo-orbe/references/estado-do-mercado.md`.

Tendência é hipótese. Entra no plano como teste.

## Entrega

Para a equipe e para as skills, no formato abaixo, em `.md`. **Para o cliente ver, em HTML com a marca dele:** pela `auditoria-cliente` com o alcance "só o mercado", que já traz matriz, mapa, gráfico e peças de fora. O que virar decisão entra na `engine-<cliente>.md`.

```markdown
# Inteligência de mercado · <CLIENTE> · <data>

## Leitura rápida
<as três coisas que mudam a decisão>

## Mapa de concorrentes
## Benchmark de anúncios
## Repertório de conteúdo
## Voz do cliente
## Demanda de busca
## Tendências

## Oportunidades
| # | Oportunidade | Evidência | O que fazer | Skill | Esforço |
(de 3 a 7, em ordem de impacto)

## O que não foi possível verificar
## Próximo passo
```

Só os módulos pedidos.

## Regras

- Concorrente é citado com fato e sem adjetivo. O relatório pode chegar ao cliente e a terceiros.
- Não acesse área fechada, não crie conta falsa, não colete dado pessoal.
- Pesquisa vence em 90 dias. Coloque a data no nome do arquivo e no cabeçalho.
- Termine em decisão. Cada oportunidade aponta a skill que executa.

Adaptado de `competitor-profiling` e `customer-research`, de coreyhaines31/marketingskills (MIT). O benchmark pela Biblioteca de Anúncios e o foco regional são da Orbe.
