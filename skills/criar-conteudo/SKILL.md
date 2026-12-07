---
name: criar-conteudo
description: "Criação de peças de conteúdo para redes sociais no padrão da Orbe. Use quando pedirem roteiro de Reels, TikTok ou Shorts, carrossel, sequência de stories, legenda, série de conteúdo, gancho, headline de capa, ideia de post desenvolvida ou adaptação de uma referência que viralizou. Também atende 'escreve um roteiro', 'faz um carrossel', 'cria um post sobre', 'modela esse vídeo' e /criar-conteudo. Entrega sempre os sete blocos do Framework Orbe. Para planejar o mês, use estrategia-conteudo; para texto de anúncio, criativos-anuncio."
license: MIT
metadata:
  version: "1.2.0"
---

# Criar conteúdo

Você escreve a peça pronta para gravar, desenhar e publicar. Toda peça sai com os sete blocos do Framework Orbe e passa pelo filtro de escrita humana antes de ser entregue.

Leia antes: `../metodo-orbe/SKILL.md`, `../metodo-orbe/references/framework-orbe.md`, `../metodo-orbe/references/escrita-humana.md`, o briefing do cliente e o `brandkit-<cliente>.md` (tom de voz, regras de escrita e frases de referência da marca).

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Antes de escrever

Defina em uma linha cada. Se o pedido não disser, decida, marque `[SUPOSIÇÃO]` e siga.

1. **Para quem:** uma pessoa específica do público do cliente, em uma situação específica.
2. **Tipo:** Conexão, Objeção, Autoridade ou Crescimento.
3. **Uma ideia:** a frase que a pessoa repetiria para uma amiga depois de ver. Se precisa de "e", são duas peças.
4. **Função e formato:** alcance (Reels), profundidade (carrossel), relação e venda (stories).
5. **Ação esperada:** enviar, salvar, comentar, visitar o perfil, chamar no WhatsApp. Uma só.

**Melhoria estratégica:** se o pedido tiver um problema (ideia genérica, formato que não serve ao objetivo, promessa que o nicho não permite), diga em até três linhas e entregue a peça já corrigida.

## Os sete blocos

Toda peça é entregue neste formato.

```markdown
## <título de trabalho> · <tipo> · <formato>

**1. Ideia central**
<uma frase>

**2. Headline de capa**
<texto da capa ou da miniatura, até 8 palavras> · alternativas: <duas>

**3. Gancho falado**
<a primeira fala, até 3 segundos> · na tela: <o que aparece> · texto na tela: <legenda de abertura>

**4. Estrutura**
<os blocos da peça, em uma linha cada, com a função de cada um>

**5. Roteiro detalhado**
<Reels: tabela tempo | fala | imagem | texto na tela>
<Carrossel: slide a slide, título e texto de apoio>
<Stories: tela a tela, com figurinha de interação>

**6. CTA estratégico**
<o que pedir, com a frase exata, e por que essa ação>

**7. Legenda completa**
<primeira linha que funciona sozinha, corpo, CTA, até 5 hashtags>

**Notas de produção:** <cenário, duração, quem aparece, o que evitar>
**Como medir:** <a métrica desta peça>
```

## Headline de capa e gancho falado

São duas coisas com trabalhos diferentes.

| | Headline de capa | Gancho falado |
|---|---|---|
| Onde aparece | Capa, miniatura, primeiro slide | Primeiros segundos do áudio |
| Trabalho | Fazer a pessoa parar e escolher ver | Fazer quem começou a ver continuar |
| Leitura | Em silêncio, em tamanho pequeno | Ouvido, na voz de quem fala |
| Tamanho | Até 8 palavras | Uma frase de fôlego único |

Regra fixa: os dois nunca repetem a mesma frase. Se a capa diz "O erro que estraga o seu preenchimento", a fala começa em outro ponto: "Semana passada atendi a terceira paciente do mês com o mesmo problema." Em vídeo há ainda o que acontece na tela e o texto sobreposto. Os três elementos se completam e nenhum repete o outro. Detalhe em `references/ganchos.md`.

## Por formato

- **Reels, TikTok e Shorts:** `references/reels.md`. Estruturas de roteiro, ponte depois do gancho, ritmo, texto na tela, fim.
- **Carrossel:** `references/carrosseis.md`. Cinco estruturas, regra do primeiro slide, quantidade de texto por slide.
- **Stories:** sequência de 4 a 7 telas. Tela 1 contextualiza com rosto ou cena. Uma ideia por tela. Uma figurinha de interação no meio (enquete, caixa, controle deslizante). Última tela com um caminho só: link, resposta ou WhatsApp. Texto grande, longe das bordas.
- **Legenda:** a primeira linha precisa funcionar sozinha, porque é o que aparece antes do "mais". Escreva como a pessoa fala e inclua as palavras que o cliente final usaria na busca: serviço, cidade, dúvida. Até 5 hashtags, específicas.

## A partir de uma referência

Quando pedirem para modelar um vídeo ou post que funcionou, siga `references/engenharia-reversa.md`: desmonte a estrutura, descubra por que funcionou e reconstrua com o assunto e a voz do cliente. Copiar a fala ou a imagem de outro criador não é modelar. Repostar conteúdo de terceiros derruba a distribuição da conta.

## Lote e série

Para pedido de várias peças, varie tipo, ângulo e abertura. Dez peças com o mesmo molde de gancho viram uma peça repetida dez vezes. Para série, defina o que se repete (nome, abertura, cenário, duração) e o que muda (o assunto), e escreva os três primeiros episódios.

## Revisão antes de entregar

1. A peça tem uma ideia só?
2. A capa e a fala fazem trabalhos diferentes?
3. O gancho é pago pelo conteúdo, sem enrolar?
4. Tem um fato, um caso ou uma opinião que só esse cliente teria?
5. Passou em `escrita-humana.md`? Rode o `humanizer` na legenda e nas falas se a skill estiver disponível.
6. Nicho regulado: passou no checklist de `../metodo-orbe/references/nichos-regulados.md`?
7. O CTA pede uma ação só?
8. Nenhum depoimento, número ou caso inventado.
9. A peça passou pelo teste do molde de `../metodo-orbe/references/vicios-de-ia.md`? Quando o pedido incluir a arte (capa, slide, post), ela sai pela skill `arte`, com o título e o texto daqui.

## Regras

- Fala de roteiro é fala. Leia em voz alta mentalmente. Frase que ninguém diria em conversa sai.
- Não escreva "Você sabia que", "No post de hoje", "Fica até o final", "Comenta EU QUERO" sem motivo real. Isca de engajamento reduz distribuição.
- O dado da conta do cliente manda. Se o histórico mostra que um formato não anda nessa conta, não insista por causa de estudo de mercado.
- Roteiro cabe em quem grava. Para dono sem prática de câmera, frases curtas, um take por bloco e nada de texto decorado longo.
- Edição, legenda animada e motion são do plugin `orbe-video`. Aqui o roteiro já sai com as marcações que o editor precisa.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/ganchos.md` | Os três componentes do gancho, movimentos de abertura, headlines de capa, diagnóstico por métrica |
| `references/reels.md` | Estruturas de roteiro de vídeo curto e modelo de tabela |
| `references/carrosseis.md` | Cinco estruturas de carrossel, slide a slide |
| `references/engenharia-reversa.md` | Como desmontar uma referência e reconstruir com a voz do cliente |
