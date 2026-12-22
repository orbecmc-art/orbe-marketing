# Primeiros passos com o cliente

> Verificado em 22/12/2026 · v1.2 · volatilidade: baixa

Plano dos primeiros 30 dias. Ele é montado em três camadas, nesta ordem:

1. **Fundação comum.** O que todo cliente precisa, seja qual for o contrato.
2. **Módulos dos serviços contratados.** Só entram os módulos do que foi contratado (a primeira pergunta de abertura).
3. **Trilha do objetivo dominante.** Ajusta a ênfase dentro dos módulos e define a métrica.

Se a auditoria de entrada foi feita, cada achado de prioridade alta vira um item da semana 1 ou 2, no módulo da frente dele, e o item de auditoria sai do plano. Se não foi feita, a auditoria é o primeiro trabalho da semana 1. Adapte prazos ao que foi contratado e marque o que depende do cliente.

## Formato de entrega

O cliente recebe em HTML com a marca dele, montado pela `design-documentos` (`../../metodo-orbe/references/formatos-de-entrega.md`). A estrutura abaixo é o conteúdo. "Fora do escopo, vale conversar", pauta do kickoff e perguntas em aberto ficam com a equipe e não entram na versão do cliente.

```markdown
# Primeiros passos · <CLIENTE>

Objetivo de 90 dias: <objetivo com número>
Como vamos medir: <métrica> · Linha de base: <número e data, ou [FALTA]>
Serviços contratados: <lista>
Trilha: <agenda local | e-commerce | lead de alto valor | autoridade>
Auditoria de entrada: <feita em DD/MM | agendada para a semana 1>

## Semana 1 · Fundação
| # | O que | Frente | Quem | Skill | Prazo |
|---|---|---|---|---|---|

## Semana 2 · Estratégia
...
## Semanas 3 e 4 · Primeira produção e primeiros testes
...
## O que precisamos do cliente
- [ ] ...
## Pauta do kickoff
1. ...
## Perguntas em aberto
- ...
## Fora do escopo, vale conversar
- <só se a leitura mostrou algo grave em frente não contratada>
## Marco de 30 dias
<o que estará pronto e qual número vamos olhar>
```

## Fundação comum

Entra em todo plano, na semana 1.

| # | O que | Skill |
|---|---|---|
| 1 | Reunião de kickoff e pedido de acessos | (pauta abaixo) |
| 2 | Completar o briefing, o brandkit e a engine com o que saiu do kickoff e com os arquivos recebidos. Confirmar com o cliente o objetivo e as cores | `novo-cliente` + `brand-kit` |
| 3 | Auditoria completa, em HTML com a marca do cliente. Se já foi feita na entrada, este item vira "apresentar e aplicar as correções de prioridade alta" | `auditoria-cliente` e a skill de cada frente |
| 4 | Registrar a linha de base: os números de hoje da métrica combinada, na engine | `auditoria-cliente` |
| 5 | Conferência de conformidade, se o nicho for regulado | `metodo-orbe` (`nichos-regulados.md`) |

No fim do mês, todo plano fecha com o relatório de 30 dias, em HTML com a marca do cliente e em PDF se ele quiser arquivar: o que foi feito, números contra a linha de base e os próximos 30 dias (`design-documentos`).

## Módulos por serviço contratado

Inclua só os contratados. Cada módulo traz o que cabe em cada período.

### Social orgânico

| Período | O que | Skill |
|---|---|---|
| Semana 1 | Correções da vitrine: nome, bio, link, destaques, fixados | `diagnostico-perfil` + `copy` |
| Semana 2 | Mapa de concorrentes e referências, com engenharia reversa do que funciona no nicho | `inteligencia-mercado` |
| Semana 2 | Linha editorial: pilares, mistura dos quatro tipos de conteúdo, formatos e frequência | `estrategia-conteudo` |
| Semanas 3 e 4 | Calendário do primeiro mês e lista de gravação | `estrategia-conteudo` |
| Semanas 3 e 4 | Primeiro lote de peças com os sete blocos, com a arte de cada uma | `criar-conteudo` + `arte` |
| Semanas 3 e 4 | Primeiro teste com hipótese escrita (gancho ou formato) | `criar-conteudo` |

### Tráfego pago

| Período | O que | Skill |
|---|---|---|
| Semana 1 | Acessos, conferência de rastreamento (Pixel e API de Conversões) e leitura da conta e do histórico | `meta-ads-orbe` |
| Semana 2 | Benchmark de anúncios do nicho e definição de dois ou três ângulos | `inteligencia-mercado` + `criativos-anuncio` |
| Semana 2 | Plano de campanha: objetivo, público, verba, o que é resultado e como o cliente devolve a qualidade do lead | `meta-ads-orbe` |
| Semanas 3 e 4 | Primeiro lote de criativos, com conceito, texto e arte | `criativos-anuncio` + `arte` |
| Semanas 3 e 4 | Campanha no ar e primeira leitura registrada, com o que muda | `meta-ads-orbe` |

### Site ou landing page

| Período | O que | Skill |
|---|---|---|
| Semana 1 | Análise da página que mais recebe visita: clareza, CTA, caminho até o WhatsApp, leitura no celular | `cro` |
| Semana 2 | Texto novo da página principal ou da landing page da oferta | `copy` |
| Semana 2 | Revisão visual: tirar a cara de IA e pôr a página dentro do brandkit | `sem-cara-de-ia` |
| Semanas 3 e 4 | Página publicada por quem cuida do site e medição ligada (toque no WhatsApp, envio de formulário) | `cro` |
| Semanas 3 e 4 | Primeiro teste de título ou de CTA, se houver volume | `cro` |

### SEO e Google

| Período | O que | Skill |
|---|---|---|
| Semana 1 | Perfil da Empresa no Google completo: categoria, serviços, fotos, horário, rotina de pedido de avaliação | `seo` (`seo-local.md`) |
| Semana 2 | Auditoria técnica básica e mapa de páginas de serviço que faltam | `seo` (`auditoria-tecnica.md`) |
| Semanas 3 e 4 | Primeiras páginas de serviço, escritas para busca e para resposta de IA | `seo` + `copy` |
| Semanas 3 e 4 | Search Console conferido e linha de base de buscas registrada | `seo` |

### WhatsApp e atendimento

| Período | O que | Skill |
|---|---|---|
| Semana 1 | Medir o tempo de primeira resposta e ler dez conversas reais, com autorização | `copy` (`whatsapp.md`) |
| Semana 2 | Roteiro de atendimento: primeira resposta, qualificação, objeções e fechamento | `copy` |
| Semanas 3 e 4 | Roteiro em uso, etiquetas combinadas e retorno semanal do que virou venda | `copy` |

### Marca e identidade

| Período | O que | Skill |
|---|---|---|
| Semana 1 | Inventário dos arquivos de logo, cores medidas e diagnóstico: manter, refinar ou rebranding | `brand-kit` |
| Semana 2 | Decisão do cliente e direção aprovada | `brand-kit` |
| Semanas 3 e 4 | Kit completo: manual em PDF, modelos e pacote de arquivos | `brand-kit` + `design-documentos` |

### Vídeo

| Período | O que | Skill |
|---|---|---|
| Semana 2 | Lista de planos para o cliente gravar e data de gravação | `orbe-video` |
| Semanas 3 e 4 | Primeiro lote editado, com legenda e capa | `orbe-video` + `arte` |

## Fora do escopo

Frente não contratada não entra no plano. Quando a leitura ou a auditoria mostrar algo grave em uma delas (página que não abre no celular, anúncio rodando sem rastreamento, Perfil da Empresa com endereço errado), registre em "Fora do escopo, vale conversar", em até três linhas, para o comercial levar ao cliente. Não prometa a entrega.

## Trilhas

A trilha não acrescenta serviço. Ela diz onde pôr o peso dentro dos módulos contratados e qual número olhar. Quando a trilha citar uma frente que não foi contratada, o item vai para "Fora do escopo, vale conversar".

### Agenda de serviço local

Clínicas, consultórios, estética, serviços com hora marcada. Fecha no WhatsApp.

- Semana 1: Perfil da Empresa no Google completo (categoria, serviços, fotos, horário) e rotina de pedido de avaliação. Ver `seo` (`seo-local.md`).
- Semana 2: roteiro de WhatsApp com primeira resposta, qualificação e agendamento. Medir tempo de primeira resposta.
- Semanas 3 e 4: conteúdo com peso em Conexão e Objeção. Se houver tráfego, campanha de mensagem com dois ou três ângulos (`criativos-anuncio` e `meta-ads-orbe`).
- Métrica: agendamentos por semana e taxa de conversa que vira agendamento.

### Venda em e-commerce

Joias, moda, calçados, produto próprio.

- Semana 1: conferir rastreamento (Pixel e API de Conversões, com o `meta-ads-orbe`), catálogo e página de produto do carro-chefe.
- Semana 2: revisão das páginas que mais recebem tráfego (`cro`) e da descrição dos produtos de maior margem (`copy`).
- Semanas 3 e 4: conteúdo com peso em Crescimento e Objeção (prova, uso real, detalhe do produto). Criativos em variação para catálogo e para coleção. Calendário de datas fortes.
- Métrica: vendas, taxa de conversão da loja e retorno sobre o investimento em anúncio.

### Lead de alto valor

Imóveis de alto padrão, energia solar, indústria, B2B, crédito.

- Semana 1: definir o que é lead qualificado e como o comercial devolve o resultado de cada lead.
- Semana 2: página de captação ou formulário com filtro de qualificação (`copy` e `cro`). Playbook de primeira abordagem.
- Semanas 3 e 4: conteúdo com peso em Autoridade e Objeção. Criativos que qualificam pelo texto (faixa de valor, perfil). Material de apoio à venda em PDF (`design-documentos`).
- Métrica: leads qualificados e custo por lead qualificado. Volume bruto de lead não conta.

### Autoridade do profissional

Médicas e médicos, advogados, especialistas que vendem pela reputação.

- Semana 1: conformidade com o conselho e identificação profissional em todo lugar.
- Semana 2: definir os dois ou três temas pelos quais o profissional quer ser lembrado. Lista das 30 perguntas mais ouvidas no consultório ou no escritório.
- Semanas 3 e 4: conteúdo com peso em Autoridade e Conexão, com o rosto do profissional. Página por serviço no site para busca e para resposta de IA (`seo`).
- Métrica: buscas pelo nome, mensagens recebidas e agendamentos de primeira consulta.

## Pauta do kickoff (60 minutos)

1. Objetivo de 90 dias e como vamos medir (10 min).
2. Oferta: carro-chefe, preço, capacidade, sazonalidade (10 min).
3. Cliente ideal e objeções ouvidas no atendimento (10 min).
4. Marca: tom, o que nunca fazer, referências (10 min).
5. Operação: quem aprova, quem grava, quem atende, prazos (10 min).
6. Acessos e próximos passos com data (10 min).

Leve as perguntas marcadas como `[FALTA]` distribuídas nos itens acima. Grave ou anote: as frases literais do cliente vão para o briefing.

## Pedido de acessos

- Instagram: acesso de parceiro pelo Meta Business, nunca senha.
- Meta Ads: conta de anúncios, Página, Pixel e catálogo compartilhados com o Business da Orbe.
- Google: gerente no Perfil da Empresa, leitura no Search Console e no Analytics.
- Site ou loja: usuário próprio da Orbe com o menor nível que permita o trabalho.
- WhatsApp Business: só o que for necessário para ver o roteiro e as etiquetas.
- Marca: manual ou brandbook, logos em SVG ou PDF vetorial e em PNG transparente, arquivos de fonte com licença. Tudo em pasta compartilhada.
- Fotos, vídeos brutos e autorizações de imagem na mesma pasta.

Senha de cliente não circula em conversa nem em arquivo do projeto.

## Marco de 30 dias

O cliente precisa enxergar três coisas: o que foi corrigido em cada frente contratada, a estratégia escrita e o primeiro número comparado com a linha de base. Se o número ainda não mexeu, o relatório diz o que foi aprendido e o que muda no segundo mês.
