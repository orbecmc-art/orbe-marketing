# Visuais

> Verificado em 07/12/2026 · v1.0 · volatilidade: média (os geradores de imagem e seus vícios mudam rápido)

Como trocar o enfeite de preenchimento por um visual que é deste cliente, e como gerar um quando há ferramenta de imagem.

## Decida o que é o visual

1. **A tela precisa de um?** Painel, configuração e a maioria das telas de sistema não precisam. Abertura de landing page e estado vazio quase sempre precisam.
2. **Há foto real do cliente?** Foto do espaço, da equipe, do produto ou do resultado permitido pelo nicho vence qualquer imagem gerada. Peça antes de gerar.
3. **Há ferramenta de imagem?** Para a abertura de uma landing page, gere uma cena do mundo do cliente como fundo da abertura inteira, com o assunto de um lado e área calma para o título do outro. Depois mostre o produto subindo da borda de baixo.
4. **Mostre o produto.** Sob a cena, ou como o visual quando não há ferramenta, monte em código uma prévia do que a página já promete. Escolha o momento que prova o título, e não o sistema inteiro. Uma clínica mostra uma semana de agenda com um horário marcado. Uma loja mostra um produto com preço e botão de compra. Use dado plausível e nome com cara de real.
5. **Escreva a cena em uma frase.** Use o mundo e o caráter da direção e escreva o assunto em uma frase simples antes de gerar. Se não cabe em uma frase, ainda não está claro.

Estes exemplos só mostram o formato de uma boa frase. Não reaproveite: derive a sua do cliente.

- Uma ferramenta que protege cópias de segurança → um farol pequeno em uma costa escura de pedra, com o facho entrando na neblina
- Um aplicativo de meditação → uma xícara de chá fumegando no parapeito, na primeira luz
- Uma transportadora → um navio de contêineres visto de cima, em um mar cinza e calmo
- Uma escola de idiomas → uma pilha de cartões escritos à mão em uma mesa de café, no sol da tarde

Fuja dos padrões da IA, a não ser que o negócio seja literalmente sobre eles: bolha brilhante, esfera, nebulosa, cromado líquido, cubo flutuante, circuito neon, holograma, cérebro luminoso, robô, foguete e cristal.

## Estilos que funcionam

Escolha um que combine com o caráter e mantenha na página inteira.

- **Fundo pintado.** Céu ou paisagem calma com um assunto, pintado como fundo de animação japonesa moderna, com céu aberto para o texto. Bom para negócio quente, esperançoso, humano.
- **Foto cinematográfica de um objeto.** Uma coisa real em luz simples e dramática sobre campo liso. Bom para negócio calmo, sério, confiável.
- **3D estilizado e suave.** Uma cena ou objeto pequeno com materiais foscos e luz gentil. Bom para negócio brincalhão ou amigável.
- **Objeto do produto.** Um objeto com cara de real, como um cartão, um celular ou um pacote, em luz de estúdio com material verdadeiro, usado como momento dentro da interface.
- **Luz e óptica.** Um fenômeno físico em campo escuro, como luz abrindo em um prisma. Bom para negócio técnico ou de dados.
- **Gravura ou impressão.** Gravura monocromática em uma tinta sobre página levemente tingida, com fonte e paleta do mesmo mundo. Bom para negócio com tradição, ofício ou voz editorial.
- **Tratamento em código sobre a imagem.** Ver o fim deste arquivo.

O que costuma falhar:

- Pedir grão de filme, grão de papel ou textura manchada no prompt. O modelo grava um xadrez fino na imagem. Se precisar de textura, ponha em código.
- Estilo de impressão em uma imagem só, com o resto da página em interface moderna. Lê como filtro.
- Vários assuntos ou colagem cheia. A ideia deixa de se ler em um segundo.
- Abstração brilhante roxa e azul de qualquer tipo.

## Objetos para os momentos

Além de cenas, gere objetos avulsos para pôr na interface: um cartão, um celular, um pacote, uma xícara, um caderno do mundo do cliente.

- Peça um objeto, em luz de estúdio, sobre fundo liso na cor exata da página, com sombra de contato suave e mais nada no quadro.
- Peça o ângulo de que o layout precisa, como "inclinado 20 graus, visto um pouco de cima".
- Se a ferramenta remove fundo, recorte o objeto. Se não, funda com máscara na cor da página.
- Ponha o objeto passando da borda de um cartão ou janela, um pouco girado, com sombra suave na cor mais escura da rampa.
- Para mostrar interface real em um aparelho gerado, gere o aparelho de frente, sem perspectiva, meça o retângulo da tela, ponha o HTML por cima e gire os dois juntos. O texto fica nítido e real.
- Tudo dentro de um visual conta a mesma história. Se a lista mostra o pedido 0142 de um cliente, o celular mostra o mesmo cliente, número e valor.

## Geração

Procure uma ferramenta de geração de imagem entre as que a sessão tem. Se houver:

- Mostre o prompt, o modelo e o tamanho e pergunte antes de rodar, porque gera custo.
- Rode uma vez. Julgue o resultado contra a frase e a paleta antes de tentar de novo, e mude o prompt em vez de sortear o mesmo.
- Salve o resultado nos arquivos do projeto, e não em link temporário.

Se não houver ferramenta e a tela pedir cena ou objeto, diga isso antes da passada de visual. Se a pessoa preferir seguir sem, deixe o espaço vazio e ponha o prompt no relatório, não na página. O espaço vazio é um degrau liso de superfície, no tamanho exato, com o raio do layout e sem texto dentro, para que nada inacabado vá ao ar por descuido.

Logo, rótulo, pessoa e produto do cliente nunca são redesenhados pelo gerador. A trava de fidelidade e as cláusulas de prompt estão na skill `arte`.

## Receita de prompt

Monte o prompt com estas partes, nesta ordem:

- **Assunto.** A frase única, concreta e física.
- **Cenário.** Onde está, simples.
- **Luz e paleta.** Casadas com a página. Diga a cor de fundo da página, para as bordas fundirem, e a direção da luz.
- **Estilo.** Uma direção clara que combine com o caráter.
- **Composição.** Onde fica o assunto para o texto ter lugar, como "assunto na metade direita, área calma e vazia à esquerda". Para cena atrás da abertura inteira, peça 16:9 ou mais largo e mantenha calmo também o quinto de baixo.
- **Exclusões.** Sem texto, sem letras, sem logo, sem interface, sem marca d'água.
- **Formato.** A proporção do espaço, com o dobro do tamanho de exibição.

## Na página

- Exporte em WebP ou AVIF com o dobro do tamanho de exibição, com texto alternativo que diz o que aparece.
- Case as bordas da imagem com o fundo da página. Se não casam, funda com uma máscara radial ou com uma camada em degradê na cor da página. Retângulo duro em página de outra cor é sinal de cara de IA.
- Deixe parada, ou com um movimento só, lento e sutil. Sem paralaxe.
- Carregue a imagem de abertura com prioridade alta e dimensões fixas, para o layout não pular.

## Tratamentos em código

Opcionais. Use um só, no visual principal, e só quando combinar com o caráter da direção. Nunca como enfeite em outros elementos.

- **Glifos.** A imagem desenhada como grade de caracteres, com o brilho escolhendo o caractere. Funciona melhor quando os caracteres vêm do material do próprio negócio: algarismos e cifrão para finanças, chaves e barras para tecnologia, nomes de notas para música. Célula de 6 a 10 px, na fonte monoespaçada da escolha tipográfica.
- **Retícula.** Pontos em grade cujo tamanho segue o brilho, em uma tinta sobre a cor da página. Combina com caráter editorial e artesanal.
- **Pontilhado.** Redução da imagem a duas ou três cores da rampa. Combina com caráter retrô, técnico e brincalhão. Faça uma vez, ao carregar.
- **Duotone.** O brilho da imagem mapeado em duas cores: a superfície mais escura da rampa e o acento ou o texto principal. É o jeito mais simples de fazer uma imagem gerada pertencer à paleta.

Regras de desempenho: leia os pixels uma vez, ao carregar, e nunca dentro do laço de animação. Anime de 8 a 12 passos por segundo, mudando poucas células por passo. Pause quando o desenho sai da tela. Limite a densidade de pixels a 2. O código de exemplo do tratamento em glifos está no repositório original, em references/effects.md.

---

Adaptado de unslop, de Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), https://github.com/heydamir/unslop, CC BY 4.0. Mantenha este crédito em cópias e adaptações. Mudanças: tradução, junção dos arquivos de visuais e de efeitos, prioridade para foto real do cliente e ligação com a skill de arte da Orbe.
