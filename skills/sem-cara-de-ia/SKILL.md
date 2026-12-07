---
name: sem-cara-de-ia
description: "Tira a cara de IA de páginas, sites, landing pages, lojas, painéis de relatório e peças em HTML, e devolve um design com caráter próprio do cliente. Acha os vícios primeiro (degradê roxo e azul, brilho, emoji de enfeite, texto que grita, espaçamento torto), define uma direção a partir do negócio e corrige em nove passadas: espaço, cor, ícones, texto, tipografia, layout, detalhes, visual e movimento. Use quando pedirem 'tira a cara de IA', 'unslop', 'essa página parece feita por IA', 'deixa com cara de estúdio', 'refina o design dessa landing page', 'revisa o visual desse site', quando uma tela mostrar esses vícios ou quando digitarem /sem-cara-de-ia. Adaptação em português da skill unslop, de Damir Sokolovsky."
license: CC-BY-4.0
metadata:
  version: "1.1.0"
  origem: "unslop, de Damir Sokolovsky (@heydamir), https://github.com/heydamir/unslop"
---

# Sem cara de IA

Esta skill adapta a unslop, criada por Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), que começou a série Unslopping no X. O original é licenciado em CC BY 4.0 e está em https://github.com/heydamir/unslop. Mantenha este crédito em qualquer cópia ou adaptação. O que mudou aqui: tradução para o português, exemplos da rotina da Orbe (página de cliente, relatório, peça em HTML), ligação com o brandkit do cliente e com as outras skills do plugin, e saída das partes de escrita da direita para a esquerda e de idiomas asiáticos, que continuam no original.

Tela feita por IA erra sempre do mesmo jeito. Toda superfície brilha, todo rótulo tem emoji, o espaçamento é o que o modelo digitou naquele dia e o texto grita. Tirar a cara de IA é consertar o acabamento e manter o produto. Seções, conteúdo e ordem ficam. O que muda é que cada tamanho, cor, palavra e imagem passa a ser uma decisão.

Tirar o vício é metade do trabalho. Uma tela limpa que serviria para qualquer empresa é o próximo modelo pronto. Toda rodada termina com uma tela que só este cliente poderia ter.

A diferença entre vício e acabamento é onde a riqueza vai. O vício espalha cor e efeito pela moldura: fundo, botão, borda, rótulo. O acabamento deixa a moldura quieta e põe a riqueza em um ou dois momentos de conteúdo que a pessoa lembra, como um objeto bem renderizado, um gráfico bonito ou uma imagem do mundo do cliente.

Trabalhe como um designer fazendo revisão de medidas, uma camada por vez, na tela inteira.

Leia antes: o `brandkit-<cliente>.md` do projeto e `../metodo-orbe/references/vicios-de-ia.md`. O brandkit manda em cor, fonte, logo e tom. Para arte de rede social gerada por imagem, a skill é `arte`. Para PDF, proposta e carrossel em HTML, a skill é `design-documentos`, e a lista de sinais daqui entra na revisão.

## Como é o resultado certo

- **Um elemento vivo.** Cada tela tem uma coisa caprichada que carrega a cor e o acabamento: um objeto, uma cena, um gráfico rico. O entorno é quieto, e por isso ela se lê na hora.
- **Moldura quieta.** Navegação, botões e texto usam os neutros e um acento. Nada brilha e nada disputa com o elemento vivo.
- **Uma ideia clara.** Dá para dizer em uma frase o que o visual mostra e por que ele é deste cliente.
- **Texto em área calma.** O título fica em uma parte da imagem ou do layout deixada vazia para ele, curto e específico, com uma ação principal e uma secundária, sem nada empilhado embaixo.
- **Produto de verdade, material de verdade.** A prévia parece o sistema real com dado plausível, e o objeto parece coisa real, com peso, luz e sombra.

Os estilos de visual que funcionam e os que falham estão em `references/visuais.md`. Exemplos prontos para estudar estão em `references/exemplos.md`.

## Passo a passo

1. **Olhe a tela.** Ache os arquivos que a montam. Se der para rodar o projeto ou abrir o arquivo no navegador e tirar um print, faça, para julgar o que a pessoa vê, e não só o código.
   - Só tem o link do site no ar? Salve a página com `node <skill>/scripts/snapshot.mjs <url> sem-cara-de-ia/original.html` e trabalhe em uma cópia. Arquivo HTML local também serve no lugar do link. Use `--dark` ou `--light` para o tema que o visitante vê. O script também salva `original.live.png`, o print da página no ar. Renderize a cópia e compare as duas antes de começar. Fundo animado por script não sobrevive à cópia: descreva na auditoria a partir da página no ar.
   - Só tem um print? Refaça a tela em um HTML estático, o mais fiel possível, e trate esse arquivo como o original.
   - Nos dois casos o resultado é uma página redesenhada em código, para entregar a quem cuida do site do cliente. Diga isso no relatório.
2. **Auditoria.** Percorra `references/sinais.md` e liste cada sinal encontrado, uma linha por sinal, com onde ele está.
3. **Decida o tamanho da mudança.** Leia a auditoria com honestidade antes de planejar.
   - **Vício pesado**, muitos sinais em cor, tipografia, ícones e texto: processo completo.
   - **Vício leve**, tela quase toda desenhada, com poucos sinais: modo polimento. Corrija só o que a auditoria achou, tire a direção da marca que já existe e mantenha paleta, fonte, layout e visual. Ideia maior, como um momento que falta ou uma cena para a abertura, vai no relatório como sugestão.
   - **Sem vício.** Diga isso com clareza e sugira no máximo dois ou três refinamentos pequenos, com valores exatos. Aplique só se a pessoa concordar. Nunca mude uma tela boa só para ficar diferente.
4. **Escreva a direção e pare.** São as cinco linhas da próxima seção. Mostre a auditoria e a direção e espere a resposta antes de editar, porque mudar a direção depois é refazer tudo. A pergunta abre em caixa de seleção (seguir, ajustar a direção, só polimento), como manda `../metodo-orbe/references/perguntas-em-caixa.md`, e não em texto no chat. Só pule a espera se a pessoa já disse para seguir direto.
5. **Corrija em nove passadas, na ordem.** Termine uma passada na tela inteira antes de começar a outra. Quando quase toda linha muda, planeje as passadas na ordem e escreva a tela nova de uma vez, desde que todas sejam aplicadas. Espaço vem primeiro porque tudo se lê diferente com o ritmo certo. Texto vem antes de tipografia e layout porque o tamanho do título decide o corpo e o lugar dele. Visual e movimento vêm por último porque precisam caber em uma tela que já funciona sem eles.
6. **Confira.** Passe o checklist do fim deste arquivo, renderize de novo e compare com a lista da auditoria. O que ainda estiver na lista é corrigido.
7. **Relate** a direção, duas ou três linhas por passada dizendo o que mudou, e todo prompt de imagem que você escreveu.
8. **Grave, quando pedirem** ou quando a equipe quiser algo para postar: o vídeo de antes e depois descrito em `references/video-antes-e-depois.md`.

Mantenha a rodada rápida. Renderize a tela para conferir no máximo três vezes. Se for gerar imagem, comece logo depois de a direção ser aprovada e siga com as primeiras passadas enquanto ela roda.

Os valores de partida de cada passada estão em `references/valores.md`.

## Direção

Antes de tocar em qualquer coisa, escreva cinco linhas curtas. Tire todas do que a página diz que o negócio faz e para quem, do briefing e do brandkit. Nunca do que está na moda.

- **Produto.** O que faz e para quem, em uma frase simples.
- **Caráter.** Duas ou três palavras concretas, como "calma, exata, um pouco quente" ou "rápida, técnica, brincalhona". Limpo, moderno, elegante, minimalista e premium não valem, porque descrevem qualquer modelo pronto.
- **Mundo.** O lugar ou o material a que o negócio pertence. Uma clínica de pele vive perto de luz de consultório e toalha branca. Uma indústria de argamassa, perto de cimento e saco kraft. Uma joalheria, perto de veludo e bancada de ourives. O mundo decide a temperatura dos neutros, o acento e o visual.
- **Momentos.** Um ou dois lugares em que a tela ganha cor, material e detalhe, tirados do que o negócio mostra. Um produto fotografado dentro da prévia, um gráfico em que cada cor é uma série, um objeto do mundo ao lado do conteúdo. Escreva quais são.
- **Assinatura.** Um detalhe pequeno que só este cliente teria, usado com constância. O ponto âmbar da Orbe, a linha de rota de uma transportadora, o sublinhado à mão de uma escola. Um detalhe, não cinco.

Os exemplos só mostram o formato da resposta. Derive a sua do cliente que está na sua frente, mesmo quando um exemplo parecer servir.

Se a marca é de verdade (arquivo de logo, cor e fonte no brandkit), ela fica e a direção se monta em volta dela. Degradê do violeta ao azul, faísca e brilho são vício mesmo dentro do logo. Não contam como marca, a não ser que o cliente diga que contam.

## 1. Espaço

- Tudo assenta em uma grade de 4 px. Margem, respiro interno, intervalo e altura fixa são múltiplos de 4. Um passo de 2 px vale para ajuste fino dentro de controle pequeno.
- Coisa igual, tamanho igual. Todas as linhas de uma lista têm a mesma altura e o mesmo intervalo. Todos os cartões de uma fileira têm o mesmo respiro interno.
- Espaço mostra agrupamento. O espaço dentro de um grupo é menor que o espaço entre grupos.
- As coisas alinham. Ícones em uma coluna, rótulos começando na mesma linha, números alinhados à direita. Nada empurrado para fora da linha com margem solta.
- O respiro segue a densidade. Painel compacto e barra lateral perto de 16, cartão de 20 a 24, borda da página de 24 a 32.
- Navegação é a parte mais densa de um sistema. Linhas de 32 a 36 de altura com 2 a 4 entre elas. O rótulo de seção fica mais perto dos próprios itens que da seção de cima. Meça a barra lateral depois da passada: é onde o espaço mais quebra.
- Tire os valores avulsos que quebram o ritmo, como 13 px ou 11 px, e troque por passos da escala.

## 2. Cor

- Parta de uma rampa de neutros com a temperatura do mundo da direção. Fundo, superfície elevada, borda e texto saem dessa rampa.
- Em sistema e painel, fundo, superfície, borda e texto ficam neutros. A pessoa olha para eles por horas e o conteúdo é que carrega a cor. Tela cujo fundo se lê como laranja, marrom, azul ou verde passou do ponto. Landing page pode levar a superfície mais para o lado do mundo.
- Três papéis de texto: principal, secundário e apagado. Não dez lilases quase iguais.
- Na moldura, um acento, usado pouco. Marca a ação principal, a seleção ou o número que importa.
- Os momentos da direção são a exceção. Dentro deles a cor pode ser rica, desde que fique no mundo e cada cor signifique algo.
- A cor de verdade da marca, do brandkit, vira o acento e sai das superfícies. Sem cor de marca, tire o acento do mundo.
- Acento com texto por cima chega a 4,5 para 1 de contraste. Se não chega, escureça o acento ou use texto escuro. Use só os pares que o brandkit lista como legíveis.
- Em tema escuro, o botão principal pode ser um quase branco da rampa com texto escuro, e o acento vive em um lugar menor.
- Cor semântica só carrega sentido (verde para alta boa, vermelho para erro) e é rebaixada para caber na paleta.
- Tire degradê de matiz em superfície, texto em degradê, brilho e sombra coloridos, lavagem radial de cor, bolha atrás do conteúdo e borda neon.
- Borda é um fio quieto: a cor do texto da rampa com 6% a 10% de opacidade.
- Em tema escuro, a profundidade vem de degraus de superfície e fios, não de sombra. Em tema claro, a sombra é neutra, suave e pequena.
- Degradê só como pequena variação de tom dentro de um neutro. Nunca de uma cor para outra.

## 3. Ícones

- Todo emoji usado como ícone ou enfeite de rótulo vira ícone de linha de um conjunto só. Use o que o projeto já tem; se não tiver, lucide.
- Um tamanho e um traço em todo lugar: 16 ou 18 px, traço de 1,5.
- O ícone leva a cor do papel de texto dele, quase sempre secundário ou apagado. Nunca cor própria.
- A caixa do ícone tem a mesma largura em toda linha e a distância até o rótulo é fixa, 8 ou 10.
- Tire o ícone que não acrescenta, como emoji em todo título de cartão. Categoria que precisa de cor ganha um ponto pequeno.

## 4. Texto

Vale tudo de `../metodo-orbe/references/escrita-humana.md`. Na tela, some a isso:

- Título diz o que o negócio faz e para quem, em palavra simples, de um jeito que não caberia em outro negócio. Use os fatos que já estão na página, sem inventar.
- Sem exclamação em texto de interface, e nunca duas seguidas.
- Sem título de saudação, como "Bem-vinda de volta, Ana! 👋". O título nomeia o contexto: o nome da página ou o período, como "Outubro de 2026".
- Rótulo curto. "Buscar", não "Busque qualquer coisa...".
- Variação diz com o que compara: "+12% contra setembro", "3 a menos que no mês passado".
- Título, subtítulo, rótulo, botão e legenda terminam sem ponto. Só parágrafo de várias frases mantém o ponto.
- Sem palavra de hype: revolucione, potencialize, desbloqueie, alavanque, transforme, solução completa, experiência única, e sem "com inteligência artificial" em tudo.
- Afirmação que não dá para conferir, como "Mais de 10 mil clientes satisfeitos" ou "10 vezes mais rápido", fica discreta e específica se o cliente confirmar que é real, e sai se não confirmar. Pergunte e liste no relatório. Em nicho regulado, confira `../metodo-orbe/references/nichos-regulados.md`.
- Dado de exemplo parece real, com número e nome plausíveis. Nunca "[X]" nem "123.456".
- Selo "PRO", "Novo ✨" ou "Beta 🚀" sai, a não ser que o produto precise mesmo, e aí vira texto discreto.

## 5. Tipografia

- Escolha a fonte pelo caráter da direção. Mantenha a fonte do brandkit. Fonte padrão que ninguém escolheu, como Inter, pode sair quando outra família serve melhor ao caráter. Uma família para a interface e no máximo uma parceira.
- Poucos tamanhos de uma escala e dois pesos, 400 e 500, com 600 no máximo para ênfase rara. Título em peso 700 a 900 só quando é escolha do brandkit, como o título condensado e pesado da Orbe. Nunca texto em degradê.
- A hierarquia vem de tamanho e cor, não de peso.
- Caixa normal em todo lugar. Rótulo como "NAVEGAÇÃO" ou "PAGO NO MÊS", em caixa alta e espaçada, vira "Navegação" e "Pago no mês".
- Texto pequeno nunca leva espaçamento negativo entre letras. Aperto só em título grande.
- Números com algarismos tabulares e um formato só na tela. Se um valor é "R$ 48.210", o outro não é "R$ 124.860,40".
- Sem itálico para ênfase.

## 6. Layout

- Mantenha as seções e a ordem. Dentro de uma seção, alinhamento e proporção podem mudar quando isso deixa a tela mais clara.
- Sistema e painel mantêm proporção de sistema. A casca ocupa a janela, barra lateral de 240 a 280 e conteúdo fluido, limitado perto de 1440 a 1600. Nunca encolha um sistema em uma coluna estreita centralizada.
- A abertura mais forte de uma landing page é uma cena. Uma imagem ocupa a abertura de ponta a ponta, o assunto fica de um lado e o título fica na parte calma e vazia da mesma imagem, com a tela do produto subindo da borda de baixo.
- Sem cena, use uma divisão assimétrica, texto de um lado e o visual com pelo menos metade da largura, ou texto sobre uma tela grande do produto. Tudo empilhado e centralizado é o padrão do modelo pronto: só serve para abertura curta sem visual.
- Em uma divisão, centralize o bloco de texto na vertical em relação ao visual. Cartões e aparelhos flutuando ao lado do texto são difíceis de equilibrar: prefira um visual sólido.
- Título longo alinha à esquerda. Texto centralizado serve para uma ou duas linhas curtas.
- Uma ação principal e no máximo uma secundária ao lado. O resto sai da abertura. Em página de cliente da Orbe, a principal quase sempre é o WhatsApp.
- Navegação quieta: logo, os links que já existem, um botão. Em tela pequena, os links viram um botão de menu.
- Componha a primeira dobra inteira. A abertura ocupa a altura da janela sem faixa morta. Se o conteúdo é mais curto, centralize ou deixe a tela do produto começar baixa e passar da borda, convidando a rolar.
- Em tela pequena, tudo empilha na ordem de leitura, o título cai para o tamanho de celular e o visual vem depois das ações. Prévia densa fica mais simples no celular, com menos linhas e colunas, em vez de encolher. Nenhum texto dela fica abaixo de 11 px.

## 7. Detalhes

- Raio aninhado. O raio de dentro é o de fora menos o respiro entre eles, nunca menor que 4. Nem tudo é pílula.
- Contagem e informação de apoio viram texto quieto, em vez de pílula brilhante.
- Gráfico fica sobre grade apagada com rótulos apagados. Sem barra arco-íris dentro de uma série, sem barra brilhante, sem dia da semana em caixa alta. Gráfico de enfeite sai e entra dado que diz algo real.
- Gráficos têm hierarquia, como o texto. Um gráfico principal é claramente a maior coisa da tela. O resto que mostra dado é menor e de outra natureza, como uma lista ordenada com barras finas ou uma tabela curta.
- Um acento por gráfico. O que importa (o mês atual, a linha acompanhada) leva o acento, e o resto fica em degraus neutros. Várias cores só quando é preciso separar séries, e mesmo assim uma lidera. Com a skill `dataviz` disponível, use-a.
- Cartão de número é número: rótulo, valor grande e variação com a comparação. Sem minigráfico, risquinho ou ícone para encher.
- Varie os tamanhos. Cartões de mesma largura lado a lado, todos com o mesmo tipo de conteúdo, leem como modelo pronto.
- O tipo de gráfico segue o dado: tendência é linha, comparação é barra, participação é uma barra empilhada ou lista com barras, meta única é barra de progresso.
- Estado ativo é um pequeno degrau de superfície com um fio de luz, e não degradê com brilho.
- Existem estados de foco e de passar o mouse, dentro da paleta, com anel de foco visível para quem usa teclado.
- O logo é o arquivo do brandkit, na versão certa para o fundo. Sem logo redesenhado.
- A assinatura da direção aparece onde faz sentido e em nenhum outro lugar.

## 8. Visual

- Enfeite de preenchimento sai. Bolha brilhante, esfera, nebulosa, cubo flutuante, grade luminosa, cérebro holográfico e robô não dizem nada sobre o negócio.
- A abertura de uma landing page ganha um visual que mostra algo verdadeiro: foto real do cliente, do espaço, do produto ou do resultado permitido pelo nicho.
- Painel e tela de sistema quase nunca precisam de imagem gerada. Os momentos saem do próprio produto.
- Com ferramenta de geração de imagem, a primeira escolha para a abertura é uma cena do mundo da direção, larga, com área calma onde o texto vai. Mostre o prompt, o modelo e o tamanho e pergunte antes de gerar, em caixa de seleção, porque gera custo. O roteiro de prompt e a trava de fidelidade de logo, pessoa e produto estão na skill `arte`.
- Sob a cena, ou no lugar dela, mostre o produto: uma prévia em código do que a página já promete, com dado plausível.
- Nunca pessoa, depoimento, antes e depois ou resultado gerado por IA apresentado como real.
- Antes desta passada, veja `references/exemplos.md`. Tire deles as qualidades (composição, luz, contenção, lugar do momento), nunca o assunto nem o layout.
- Como escolher o assunto, a receita de prompt e como pôr a imagem na página estão em `references/visuais.md`.

## 9. Movimento

- Tire o movimento que repete sem motivo: pulsar em coisa que não é ao vivo, brilho passando em título, respiração de luz, elemento flutuando e paralaxe.
- Tire a transição que pega tudo, a mola que quica, o cartão que cresce ao passar o mouse e qualquer coisa que ande mais que alguns pixels.
- Fique com o movimento que explica. Passar o mouse é uma troca rápida de cor ou de superfície, apertar é uma redução mínima, menu aparece e sobe alguns pixels de onde abre, número que muda faz a contagem.
- Anime só cor, fundo, borda, opacidade e transformação. Nunca largura, altura, posição, margem nem desfoque grande.
- Uma curva de aceleração e poucas durações na tela inteira.
- No máximo uma entrada ao carregar, curta, para o conteúdo principal. Não cada cartão voando de um lado.

## Não faça

- Não renomeie o produto nem a marca. Mantenha o logo de verdade como está.
- Não mude o que o negócio é. Recursos, conteúdo e ordem das seções ficam, a não ser que peçam mais. Conteúdo de exemplo que não diz nada pode dar lugar a conteúdo que diz.
- Não troque enfeite retirado por enfeite novo, nem uma moda por outra: vidro, grão, ruído, neon, grade de cartões.
- Não invente recurso, afirmação, depoimento nem dado.
- Não caia no mesmo visual para todo cliente. A direção decide a paleta, a fonte e o visual, e não o hábito.

## Checklist

- [ ] A direção está escrita e toda passada segue a direção e o brandkit
- [ ] Todo espaço está na escala de 4 px e coisas iguais têm tamanho igual
- [ ] Ícones, rótulos e números ficam cada um em uma coluna alinhada
- [ ] Uma rampa de neutros, três papéis de texto, um acento com contraste suficiente
- [ ] Nenhum degradê de matiz, texto em degradê, brilho, sombra colorida nem bolha de cor
- [ ] Nenhum emoji na interface
- [ ] Um conjunto de ícones, em um tamanho e um traço
- [ ] Fonte escolhida pelo caráter ou pelo brandkit, sem rótulo em caixa alta espaçada, sem itálico de ênfase, sem aperto em texto pequeno
- [ ] Nenhuma exclamação, nenhum ponto em texto curto, nenhum título de saudação, nenhuma afirmação sem conferir
- [ ] Números em um formato, com algarismos tabulares e padrão brasileiro
- [ ] Raios aninhados fecham a conta
- [ ] A abertura tem visual de verdade ou prévia do produto com um momento, nunca enfeite e nunca espaço reservado com legenda
- [ ] A primeira dobra está composta inteira, sem faixa morta
- [ ] Nenhum movimento em repetição nem quicando, uma curva só, nenhuma propriedade de layout animada
- [ ] Teste do molde. Trocando o nome do cliente pelo de outro, a tela ainda serviria? Se sim, aperte a direção no texto, no visual e na assinatura

## Entrega

- A tela corrigida, no código do próprio projeto ou em um HTML para quem cuida do site.
- A auditoria, a direção em cinco linhas e o que mudou por passada.
- O que ficou como sugestão, as afirmações a confirmar com o cliente e os prompts de imagem.
- Próximo passo: quem publica, e se a página volta para a skill `cro` ou `copy`.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/sinais.md` | Lista de sinais de cara de IA, cada um com a correção |
| `references/valores.md` | Escala de espaço, rampas de neutros, fontes, raios, sombras e tempos |
| `references/visuais.md` | Como escolher, gerar e encaixar o visual, e tratamentos de imagem em código |
| `references/exemplos.md` | Telas prontas do autor para estudar, em `assets/refs/` |
| `references/video-antes-e-depois.md` | Vídeo curto da tela se corrigindo, para postar |
| `scripts/snapshot.mjs` | Salva uma página no ar em um HTML único para trabalhar |
| `scripts/story.mjs` | Gera o vídeo de antes e depois (usa `scripts/story-path.mjs`) |

Os scripts são os do original, sem alteração. Precisam do Node e do Playwright (`npm install -D playwright` e `npx playwright install chromium`). O vídeo precisa também do ffmpeg. Para apontar um Chrome já instalado, defina a variável de ambiente CHROME_PATH.
