# A vitrine ideal

> Verificado em 22/12/2026 · v1.0 · volatilidade: média (o Instagram muda campos e limites)

Cada ponto recebe quatro respostas: **o que está lá hoje**, **o que o mercado faz**, **o ideal para este cliente** e a **situação** (positivo, ajustar, refazer, não verificado). O ideal nasce de três coisas juntas: o que os concorrentes que vendem fazem, o espaço que eles deixam vago e o objetivo definido para o cliente. Copiar o melhor concorrente não é ideal, é ficar igual a ele.

Situação:

- **Positivo:** cumpre o papel. Diga por que e mande manter.
- **Ajustar:** a base serve, falta uma peça.
- **Refazer:** confunde, afasta ou contradiz o preço da marca.

## 1. Nome de usuário

Serve se alguém consegue digitar depois de ouvir uma vez. Problemas: ponto e sublinhado no meio, abreviação que só a equipe entende, número sem motivo, cidade no nome quando o cliente vende para o Brasil.

Trocar o usuário custa: quebra link antigo, marcação e material impresso. Só recomende quando o ganho for claro, e entregue duas opções com a disponibilidade verificada. Se não deu para verificar, escreva `[FALTA: disponibilidade]`.

## 2. Campo nome

É o texto em negrito acima da bio e entra na busca do Instagram. Repetir o nome de usuário desperdiça o espaço.

Fórmula: **produto ou especialidade + cidade ou recorte + marca**. "Aliança sob medida em Goiânia | Nome". Quem vende para todo o Brasil troca a cidade pelo recorte ("Óculos autoral").

- Trabalhe com até 64 caracteres, com o essencial nos 30 primeiros, porque o resto pode sair cortado. [NC: guias divergem entre 30 e 64; o próprio campo mostra o limite na hora de editar.]
- Use a palavra que o cliente final digita, e não o termo técnico. Confira nas sugestões da busca e nas avaliações.
- Compare com o campo nome dos concorrentes: a palavra que nenhum usa e o público procura é a primeira escolha.

## 3. Foto de perfil

Teste em três tamanhos: grande, no topo do perfil, e minúscula, no comentário. O que não se lê na minúscula não existe.

| Cliente | Ideal | Evite |
|---|---|---|
| Marca com símbolo | Símbolo oficial sozinho, sobre a cor principal, com respiro | Logo completa com slogan |
| Marca só com nome escrito | Nome curto em uma linha, contraste alto. Se a marca não tem símbolo, isso é pedido para a skill `brand-kit`, e não motivo para inventar um | Recortar uma letra da logo por conta própria |
| Profissional | Rosto nítido, olhando para a câmera, fundo limpo na cor da marca | Foto de corpo inteiro, grupo, formatura |
| Loja física | Símbolo ou nome. Fachada só quando ela é a marca | Montagem com telefone e endereço |

No JSON, `foto` aceita `imagem` (o arquivo original), `ajuste: "conter"` para logo, `fundo` e `cor`. No perfil ideal, use sempre o arquivo oficial. Texto simples no lugar da logo só em rascunho.

Compare as fotos lado a lado com as dos concorrentes: se três deles usam preto, a cor do cliente é vantagem.

## 4. Bio

Limite de 150 caracteres [S: Metricool, atualizado em 15/12/2026]. De três a cinco linhas, cada uma com um trabalho:

1. **O que é e para quem**, com o produto pelo nome.
2. **Por que este**, com fato: preço de partida, tempo, material, número que se comprova.
3. **O que tira o medo**: prazo, troca, garantia, onde fica, registro profissional.
4. **O que fazer agora**, ligado ao link.

Como chegar nela:

1. Liste o que os cinco concorrentes dizem na bio. O que todos dizem não diferencia.
2. Marque o que nenhum diz e o cliente pode provar.
3. Pegue a maior dúvida dos comentários e das avaliações e responda em uma linha.
4. Escreva, conte os caracteres e leia em voz alta.

Entregue a recomendada e uma alternativa, e explique a escolha linha por linha em `ideal`. Fora: "eternizando momentos", "sua melhor versão", "qualidade e confiança", fileira de emoji. Telefone na bio só quando não há botão de contato: ele não é clicável ali e ocupa o espaço do argumento.

## 5. Link e botões

Um destino principal, que cumpre a promessa da bio. WhatsApp com mensagem pronta que já diz o assunto. Página de links com até quatro opções, a que vende em primeiro, com a cara da marca. Conte os toques até a conversa: mais de dois é ajuste.

## 6. Destaques e capas

Destaque é o menu do perfil. A ordem segue a decisão de compra, da esquerda para a direita, e os quatro ou cinco primeiros são os que aparecem sem arrastar.

| Dúvida do cliente final | Destaque | O que vai dentro |
|---|---|---|
| Quanto custa? | Preço | Faixas, o que muda o valor, parcelamento |
| Como funciona? | Como comprar | Passo a passo, do primeiro contato à entrega |
| Dá para confiar? | Clientes | Cliente real, com autorização, falando do resultado e do processo |
| E se eu não gostar? | Troca ou Garantia | Prazo e regra, em linguagem simples |
| Onde fica? | Loja ou Endereço | Fachada, como chegar, horário |
| Qual serve para mim? | Guia | Comparação, medida, tipo de rosto, tipo de pele |

Troque pelos medos que apareceram na coleta: o exemplo é ponto de partida. Limite a sete. Junte o que se repete, arquive o vencido e use nome curto, que não seja cortado.

**Capas:**

- Um sistema só para todas: mesmo fundo, mesmo traço, mesmo tamanho de desenho.
- Três caminhos que funcionam: símbolo de linha sobre a cor da marca; detalhe fotografado do próprio produto; palavra curta com a fonte da marca. Escolha um pela marca, e não misture.
- Fundo na cor principal ou no neutro da marca. Alterne no máximo dois fundos.
- Desenho no centro: o círculo corta as bordas. Arte em 1080 x 1920, com o desenho dentro do quadrado central.
- Mostre todas as capas no perfil ideal. O campo `simbolo` da ferramenta desenha a proposta; a arte final sai pela skill `montar-arte`.

## 7. Fixados

Os três contam uma história para quem acabou de chegar:

| Papel | Pergunta que responde | De onde tirar |
|---|---|---|
| Apresenta | O que é isso e por que existe? | A peça que melhor explica, ou uma nova |
| Prova | Funciona? Alguém como eu comprou? | A peça de cliente ou de processo com melhor resultado |
| Vende ou tira o medo | Quanto custa e como faço? | A objeção campeã dos comentários |

Para cada um: título da capa, formato, o papel e se já existe ("fixar o Reel tal, de 41 mil") ou se precisa gravar. Fixado de data comemorativa que passou, sorteio encerrado e lançamento velho é "refazer".

## 8. Feed, primeira dobra

Olhe as nove primeiras capas de longe. Dá para dizer o que a marca vende? As capas se leem em miniatura? Tem gente? Os formatos variam? A cor da marca aparece sem virar tapete?

Diga o que entra e o que sai em termos de capa ("título de até cinco palavras, produto na mão, sem moldura"), e não "melhorar a estética".

## Exemplo de um ponto bem escrito

> **Destaques · Refazer**
> **Hoje:** nove destaques, quatro com o último story de 2024. "Promo" abre a fila e está vencido desde maio.
> **Mercado:** três dos cinco concorrentes têm "Clientes" em primeiro. Nenhum tem preço.
> **Ideal:** cinco destaques, nesta ordem: Preço, Como fazer, Clientes, Garantia, Loja. Preço abre a fila porque é a pergunta mais repetida da amostra (17 comentários) e o lugar está vago na cidade.
