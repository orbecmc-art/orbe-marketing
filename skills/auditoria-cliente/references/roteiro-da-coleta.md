# Roteiro da coleta

> Verificado em 22/12/2026 · v1.0 · volatilidade: média (o acesso ao Instagram e à Biblioteca de Anúncios muda)

A auditoria é tão funda quanto a coleta. Reserve a maior parte do tempo para olhar, e só depois escreva.

## Por onde se enxerga cada coisa

| Fonte | Mostra | Não mostra |
|---|---|---|
| Navegador da pessoa, com o Instagram aberto (extensão do Claude no Chrome) | Perfil inteiro, foto, bio, destaques, fixados, visualizações dos Reels, comentários, concorrentes | Alcance, salvamentos e envios, que são privados |
| Prints do cliente ou da equipe | O que foi fotografado | O resto. Peça a lista abaixo |
| Conta do cliente conectada (conector de Meta) | Publicações, curtidas e comentários da conta vinculada; gasto, reproduções, visitas e conversas de cada anúncio | Concorrente |
| Biblioteca de Anúncios da Meta (site ou conector) | Anúncios ativos de qualquer página e desde quando estão no ar | Verba e resultado |
| Busca na web e leitura de página | Site, preço, política de troca, notícias, avaliações, Reclame Aqui | Instagram: ele recusa leitura automática |

**Regra do navegador:** só com o sim da pessoa, em aba nova, só leitura. Não curta, não siga, não abra story de terceiros se a pessoa não quiser aparecer na lista de quem viu, não envie mensagem. Se o Instagram pedir login ou verificação, pare e avise.

**Prints a pedir quando não houver navegador:** topo do perfil, a fileira de destaques inteira, as capas dos fixados, as doze últimas capas, a aba de Reels com as visualizações à mostra, Insights de 30 dias (visão geral, conteúdo por alcance e público) e o topo do perfil de cada concorrente.

## Ordem de trabalho

### 1. O perfil do cliente

Anote, com data:

- Nome de usuário, campo nome, bio linha por linha, link e para onde ele leva, botões, seguidores, seguindo, número de publicações.
- Foto de perfil: baixe ou fotografe. Olhe também em tamanho pequeno.
- Destaques: nome, capa, ordem, conteúdo e data do último item de cada um.
- Os três fixados: tema, data, resultado e o papel que cada um cumpre.
- As nove últimas capas, como conjunto.

### 2. As publicações do cliente

Amostra: as últimas 30, ou os últimos 90 dias. O piso é 12. Para cada uma: link, data, formato, tema, visualizações (ou curtidas e comentários, quando a visualização não aparece), tipo do Framework Orbe e uma linha sobre a abertura.

Depois procure os **recordes históricos**: role a aba de Reels e anote as cinco peças com mais visualizações, mesmo antigas. O que funcionou há um ano e foi abandonado é um dos achados que mais surpreende o cliente.

Leia os comentários das cinco melhores e das três piores. Pergunta repetida é pauta de Objeção.

### 3. Quanto disso foi comprado

O número que o Instagram mostra no Reels soma as reproduções de anúncio. Um recorde pode ser verba, e copiar o formato errado custa um mês de conteúdo. Com a conta de anúncios do cliente conectada, faça só leitura:

1. Liste os anúncios do período com gasto, reproduções, resultado e custo por resultado.
2. Ligue cada anúncio à publicação de origem: o criativo traz o identificador da mídia (`source_instagram_media_id`), e a lista de mídias da conta traz o link.
3. Some as reproduções por publicação e preencha `pago` no JSON. A página passa a separar alcance próprio de anúncio, e as medianas usam só o próprio.
4. Compare os custos. O anúncio com a conversa mais barata costuma revelar a dúvida que o perfil não responde. Leve para `anuncios.desempenho`.

O desconto é estimativa, porque são medidas de sistemas diferentes: diga isso em `metodo`. Curtida e comentário servem de segunda leitura. Sem acesso à conta, veja as datas na Biblioteca de Anúncios: anúncio que começa dias depois de um recorde é indício de impulsionamento. Declare em `metodo.nao_verificado` e não chame o recorde de espontâneo.

### 4. O que vem depois do clique

Abra o link da bio no tamanho de celular. Conte os toques até o WhatsApp ou a compra. Anote preço, prazo, troca, parcelamento, prova social, o que está escondido e o que está quebrado.

### 5. Google

Busque "<serviço> em <cidade>", "<nome do cliente>" e "melhor <serviço> em <cidade>". Anote quem aparece, a nota, o número de avaliações e a data da última. Leia ao menos 20 avaliações do cliente e 20 dos concorrentes, começando pelas de uma a três estrelas.

### 6. Concorrentes e referências

De 5 a 8 perfis: ao menos três da praça, um que resolve o mesmo problema de outro jeito e uma ou duas referências de fora. Para cada um, repita o passo 1 em versão curta e pegue as cinco melhores peças dos últimos 90 dias e as duas ou três que afundaram. Anote o preço à vista e o que reclamam.

### 7. Peças de fora

Procure fora da lista de concorrentes: o mesmo nicho em outra cidade, outro país, e nichos vizinhos com a mesma decisão de compra. O critério está em `mercado-e-conteudo.md`.

### 8. Anúncios

Biblioteca de Anúncios, filtro Brasil, anúncios ativos, por nome de página e por palavra do nicho. Anote quantos estão ativos, a data do mais antigo e do mais novo, a mensagem e o destino. O cliente entra na lista.

## Como anotar

Uma linha por observação, já no formato que a página pede:

`fonte · data · o que foi visto · número · link ou nome do print`

Número arredondado pelo Instagram fica arredondado ("32,8 mil"). Não transforme em exato. Peça sem número visível entra como `[FALTA]`.

## Três níveis de certeza

| Nível | Exemplo | Como escrever |
|---|---|---|
| Fato | O concorrente tem 22 anúncios ativos em 02/12 | Afirme, com fonte |
| Indício | O anúncio mais antigo está no ar há quatro meses | "Sugere que dá resultado" |
| Leitura | A praça não explora bastidor | Diga que é leitura e mostre a amostra |

## Quando a coleta para no meio

- Perfil fechado, bloqueio ou navegador recusado: siga com o que é público, marque os pontos como `nao_visto` e monte em `--rascunho`.
- Auditoria antiga do cliente pode servir de base, com a data dela à mostra. Não apresente número velho como atual.
- Liste em `metodo.nao_verificado` o que ficou de fora e o pedido exato que resolve ("print da aba de Reels de @concorrente").
