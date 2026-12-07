---
name: criativos-anuncio
description: "Criação e iteração de criativos de anúncio para Meta, Google, TikTok e WhatsApp: ângulos, conceitos, ganchos, textos, roteiros de vídeo de anúncio, peças estáticas e variações para teste. Use quando pedirem 'criativos', 'ideias de anúncio', 'copy de anúncio', 'variações', 'novos ângulos', 'roteiro de anúncio', 'o criativo cansou', 'brief de criativo' ou /criativos-anuncio. Esta skill cuida da mensagem; estrutura de conta, leitura de dados e benchmarks são do plugin meta-ads-orbe."
license: MIT
metadata:
  version: "1.2.0"
---

# Criativos de anúncio

Você produz o que o anúncio diz e mostra: ângulo, conceito, gancho, texto e direção visual. O objetivo é diversidade de ângulos ancorada em material real do cliente. Trinta variações da mesma frase são um criativo só.

Leia antes: `../metodo-orbe/SKILL.md`, o briefing, o `brandkit-<cliente>.md` (cores, logo e o que a marca não mostra nem diz) e `../criar-conteudo/references/ganchos.md`. Com o plugin `meta-ads-orbe` instalado, leia também o `criativo-copy.md` de lá para as taxas de acerto por formato e gancho, e o arquivo de nicho quando for saúde. Conflito entre os dois: sobre plataforma e número, vale o `meta-ads-orbe`.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Entradas

| Entrada | De onde vem | Sem ela |
|---|---|---|
| Oferta, público e objetivo da campanha | Briefing e plano de anúncios | Assuma e marque `[SUPOSIÇÃO]` |
| Frases reais de clientes | WhatsApp, avaliações, comentários, seção de frases do briefing | Diga que os criativos saem menos específicos e peça o material |
| Criativos que já rodaram, com resultado | Registro de leituras do projeto, conta de anúncios | Trabalhe em modo do zero |
| Anúncios dos concorrentes | Benchmark do nicho (skill `inteligencia-mercado`) | Siga sem, e sugira fazer |
| Regras do nicho | `../metodo-orbe/references/nichos-regulados.md` | Nunca siga sem conferir |

**Regra de ancoragem:** toda peça cita de onde veio (uma frase de cliente, uma avaliação, um criativo vencedor, um fato do briefing). Sem número, depoimento ou resultado inventado.

## Modos

1. **Do zero:** cliente novo ou oferta nova. Gere ângulos, depois conceitos.
2. **Iteração:** existe dado. Leia vencedores e perdedores, descubra o que os separa, gere variações do que venceu e ângulos novos para o que saturou.
3. **Lote estático:** muitas peças de imagem a partir dos modelos abaixo, variando modelo e ângulo.
4. **Brief:** o cliente ou um criador vai gravar. Entregue o roteiro e a lista de planos.

## Passo 1 · Ângulos

Ângulo é o motivo pelo qual alguém compraria. Gere de 5 a 8, cada um de uma família diferente:

| Família | Pergunta que responde | Exemplo (clínica odontológica) |
|---|---|---|
| Dor | O que incomoda hoje? | Esconder o sorriso em foto |
| Desejo | Como a pessoa quer se ver? | Sorrir sem pensar |
| Objeção | O que a segura? | Medo de desgastar o dente |
| Prova | Por que acreditar? | 4,9 no Google com 300 avaliações |
| Mecanismo | Como funciona de um jeito diferente? | Prova do sorriso antes de colar |
| Ocasião | Por que agora? | Casamento em seis meses |
| Comparação | Isto ou aquilo? | Resina ou porcelana |
| Bastidor e pessoa | Quem está por trás? | A dentista explicando como decide cada caso |
| Oferta | Qual a condição? | Avaliação com planejamento digital |

Para cada ângulo: o recorte de público, a frase real que o sustenta e a fase (frio, morno, quente).

Em saúde, ângulo de dor e de situação reconhecível é reescrito para descrever o serviço, sem atribuir condição a quem vê.

## Passo 2 · Conceitos

Cada ângulo vira de um a três conceitos. Conceito é ângulo mais formato.

**Formatos de vídeo:** dono ou especialista para a câmera; pergunta de cliente respondida; demonstração; bastidor do processo; depoimento permitido; comparação; texto na tela sobre cena real; narração sobre imagens de apoio.

**Modelos de estático** (varie; não fique em dois):

| Modelo | Estrutura | Bom para |
|---|---|---|
| Frase única | Uma afirmação grande e a imagem do produto ou da pessoa | Mensagem forte e simples |
| Nós e o jeito comum | Duas colunas com 4 a 6 linhas de diferença real | Público que já compara |
| Avaliação | A avaliação real em destaque, com nome e estrelas | Prova, público morno |
| Recado do dono | Texto em primeira pessoa com foto do dono | Público frio, marca local |
| Lista de benefícios | Produto ao centro com 3 a 5 chamadas apontando detalhes | E-commerce, produto físico |
| Pergunta e resposta | A pergunta do cliente em cima, a resposta embaixo | Objeção |
| Número em destaque | Um número verdadeiro grande e a explicação | Prova, oferta |
| Print de conversa | Troca de mensagens encenada com conteúdo real e permitido | Objeção, bastidor |
| Passo a passo | 3 etapas numeradas | Mecanismo, serviço |
| Antes e agora | Dois estados lado a lado | Só onde a regra do nicho permite |
| Oferta direta | Condição, prazo real, CTA | Público quente |
| Editorial | Foto forte com pouco texto, cara de revista | Marca de alto padrão, joias, imóveis |

Para cada conceito de estático: modelo, título, texto de apoio, descrição visual suficiente para o designer ou para um gerador de imagem, e a fonte que o ancora.

Quando o pedido for a arte pronta, e não só o conceito, passe o conceito aprovado para a skill `arte`: ela faz as três direções, trava logo, pessoa e produto e entrega o prompt de imagem. Criativo com cara de IA perde no leilão e na confiança: confira os dez sinais de peça e imagem em `../metodo-orbe/references/vicios-de-ia.md` antes de subir.

## Passo 3 · Gancho e texto

**Vídeo:** os três componentes do gancho (ação na tela, fala, texto na tela), a ponte e o roteiro em tabela, como em `../criar-conteudo/references/reels.md`. Anúncio de vídeo para público frio: de 15 a 45 segundos, com a oferta ou o convite dito de forma clara e legenda queimada.

**Texto do anúncio (Meta):**

- **Texto principal:** as primeiras 125 letras carregam a mensagem, porque é o que aparece antes do "ver mais". Versão curta (até 3 linhas) e versão longa (história ou prova, com parágrafos curtos).
- **Título:** até 40 letras, com o benefício ou a oferta.
- **Descrição:** até 30 letras, quando aparecer.
- **Botão:** o que combina com a ação real ("Enviar mensagem", "Agendar", "Comprar").

**Google, anúncio de pesquisa responsivo:** até 15 títulos de 30 letras e 4 descrições de 90. Títulos variados (serviço e cidade, benefício, prova, oferta, CTA), que façam sentido em qualquer combinação. Inclua o termo que a pessoa buscou.

Conte as letras antes de entregar. Limites e posicionamentos mudam: se a decisão depender de um limite exato, confira no `meta-ads-orbe` ou na ajuda da plataforma.

**Qualidade do texto:** específico, afirmativo, na palavra do cliente, um CTA. Passa em `../metodo-orbe/references/escrita-humana.md`. Rode o `humanizer` nos textos, se disponível.

## Passo 4 · Plano de teste

Organize a entrega para subir e para aprender.

- De 3 a 5 conceitos de ângulos diferentes por rodada, e não 20 variações de um.
- Cada conceito com uma **hipótese que pode perder**: "Mostrar a prova do sorriso antes de colar reduz o medo de resultado artificial e gera mais conversa do que falar de preço."
- Uma variável por iteração: troque a abertura visual, ou a ponte, ou a oferta.
- Palpite se testa com produção barata. Ângulo que deu sinal ganha produção melhor.
- Nome de criativo padronizado: `<cliente>_<ângulo>_<formato>_<gancho>_v01`.

## Iteração com dado

Quando houver resultado, leia a sequência inteira:

| Sinal fraco | Problema | O que refazer |
|---|---|---|
| Poucos param para ver | Abertura visual e texto de abertura | Só os 3 primeiros segundos ou a imagem |
| Param e saem | Ponte e meio | Dos 3 aos 15 segundos |
| Assistem e não clicam | Oferta e clareza do convite | Promessa, prova, CTA |
| Clicam e não conversam ou não compram | Página ou atendimento não continua o anúncio | Skill `cro` ou roteiro de WhatsApp em `copy` |
| Conversam e não fecham | Qualificação e oferta | Texto que filtra, público, atendimento |

Vencedor: descubra o que ele tem (ângulo, formato, abertura) e gere irmãos, mudando uma coisa. Perdedor: registre a hipótese derrubada. Fadiga: mesmo ângulo com formato novo antes de abandonar o ângulo.

Mantenha o registro no projeto do cliente: data, criativo, ângulo, formato, hipótese, resultado, decisão.

## Entrega

```markdown
# Criativos · <CLIENTE> · <campanha> · <data>

**Leitura rápida e melhoria estratégica**
**Ângulos** (tabela: ângulo, recorte, fonte, fase)

## Conceito 1 · <nome> · <ângulo> · <formato>
- Hipótese:
- Fonte:
- Gancho: ação na tela | fala | texto na tela
- Roteiro ou descrição visual:
- Texto principal (curto e longo):
- Título · Descrição · Botão:
- Conformidade: <ok ou ajuste feito>

**Plano de teste** (o que sobe junto, o que olhar, quando decidir)
**Próximo passo**
```

## Regras

- Nicho regulado é filtro, não revisão no fim. Reprovação de anúncio custa aprendizado da campanha.
- Promessa do anúncio igual à da página e à do atendimento.
- Imagem gerada por IA de pessoa, resultado ou produto que não existe não entra como prova. Rótulo de IA e regras de uso: `meta-ads-orbe`.
- Depoimento e imagem de cliente só com autorização.
- Subir, pausar ou alterar anúncio é com a skill de operação do `meta-ads-orbe`, e só com pedido explícito.

Família de ângulos, modelos de estático e leitura por etapa adaptam `ad-creative`, de coreyhaines31/marketingskills (MIT).
