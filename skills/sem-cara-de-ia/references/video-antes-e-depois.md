# Vídeo de antes e depois

> Verificado em 07/12/2026 · v1.0 · volatilidade: média (depende do script original e das versões de Playwright e ffmpeg)

Um vídeo curto em que a tela se corrige sozinha, etapa por etapa, com medidas em vermelho sobre os vícios. Serve para a Orbe mostrar o próprio trabalho e para o cliente postar a reforma da página. Olhe `assets/refs/story-dashboard-frames.webp` antes de montar: são oito quadros do vídeo de referência, em ordem.

Só faça quando pedirem. Acrescenta alguns minutos à rodada.

## Como o vídeo funciona

- **Nada é trocado, tudo se transforma.** É uma página só, e cada etapa muda apenas CSS. Respiro, intervalo, tamanho, cor, raio e sombra vão do valor antigo ao novo no lugar.
- **Em onda.** Os elementos começam com poucas dezenas de milissegundos de diferença, do alto à esquerda para baixo.
- **O texto rola.** O texto que muda desfoca e as palavras novas sobem letra por letra.
- **Medidas primeiro.** O vício ganha caixa de seleção vermelha com etiqueta. A etapa de espaço mostra medidas vermelhas que ficam brancas quando corrigidas. A etapa de detalhes contorna os cantos com o raio.
- **Fechado e curto.** Quadrado, fechado na parte que mais muda, para ler no celular, com cerca de 10 segundos.

## Como montar

1. **Um arquivo.** Monte `story.html` em uma pasta própria: uma cópia independente da tela original, com os estilos dentro do arquivo. As regras originais ficam como estão; são a etapa 0.
2. **Etapas.** De três a cinco, juntando passadas para que cada uma mude algo visível. Liste no cabeçalho, em uma marcação meta de nome unslop-steps, com os nomes separados por vírgula. O script reconhece as etapas pelo nome em inglês: um nome com Spacing mostra as medidas de espaço e um nome com Details mostra o contorno dos cantos. Exemplo de conteúdo: "Spacing, Color and icons, Type and copy, Details".
3. **Cada etapa é CSS por cima.** As mudanças da etapa 1 ficam sob a classe s1, as da etapa 2 sob s2, e assim por diante. As classes se somam. Mude valores, nunca estrutura, para o navegador conseguir fazer a transição.
4. **O que não faz transição.**
   - Degradê, brilho e lavagem: ponha em camada própria e leve a opacidade a zero, com a cor sólida mudando por baixo.
   - Pílula: escreva o raio como metade da altura, como 23 px, e não 9999 px.
   - Texto que muda: um elemento de classe swap, com o atributo data-at indicando a etapa, e dentro dele um trecho de classe from e outro de classe to. No máximo oito trocas por vídeo. Peso, tamanho e cor mudam sozinhos e não precisam de troca.
   - Emoji que vira ícone: os dois empilhados na mesma caixa, com a opacidade cruzando na etapa.
   - O que some leva o atributo data-out com o número da etapa. O que aparece leva data-in, com o espaço já reservado.
5. **Medidas.** O atributo data-gap vai nos blocos de uma pilha vertical, de quatro a seis por pilha. O atributo data-radius vai em dois a quatro botões e cartões cujo canto muda. O atributo data-slop, com um rótulo curto, marca o vício no primeiro momento, no máximo cinco.
6. **Só a tela e o fundo dela.** Sem janela, borda nem sombra extra. A página do vídeo renderiza com 1440 de largura e pelo menos 900 de altura.
7. **Câmera.** Uma marcação meta de nome unslop-frame, com x, y e largura em pixels da página, diz que parte ocupa o quadro. Feche em onde a mudança é mais visível.
8. **Gere.** `node <skill>/scripts/story.mjs pasta/story.html saida.mp4`, quadrado por padrão, ou com --wide para 16:9. Com --play no lugar do arquivo de saída, o vídeo roda em uma janela do navegador para conferir. Tire alguns quadros com o ffmpeg e olhe antes de entregar.
9. **O arquivo do vídeo é peça de apresentação.** O resultado limpo continua indo para o projeto em código normal, sem as classes e os atributos do vídeo.

Todo vídeo sai com um crédito pequeno "unslop by @heydamir", como a licença pede. Não remova. O script é `scripts/story.mjs`, o do original, sem alteração.

---

Adaptado de unslop, de Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), https://github.com/heydamir/unslop, CC BY 4.0. Mantenha este crédito em cópias e adaptações. Mudanças: tradução e resumo.
