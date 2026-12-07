# Tipografia, grade e cor

> Verificado em 07/12/2026 · v1.0 · volatilidade: baixa

## Fontes disponíveis

Em `assets/fontes`, todas com licença livre (OFL). Só os pesos listados existem; não peça ao CSS um peso que não está na pasta, porque o navegador simula e o resultado fica ruim.

| Família | Pesos | Caráter | Uso |
|---|---|---|---|
| Instrument Sans | Regular, Itálico, Bold, Bold Itálico | Sem serifa neutra, contemporânea | Texto e títulos |
| Work Sans | Regular, Itálico, Bold, Bold Itálico | Sem serifa aberta, muito legível | Texto longo, tabela |
| Outfit | Regular, Bold | Geométrica, amigável | Títulos, peça de rede social |
| Bricolage Grotesque | Regular, Bold | Grotesca com personalidade | Títulos |
| Big Shoulders | Regular, Bold | Condensada, industrial | Títulos grandes, números |
| Lora | Regular, Itálico, Bold, Bold Itálico | Serifa de texto, calorosa | Texto longo, e-book |
| Crimson Pro | Regular, Itálico, Bold | Serifa clássica de livro | Texto longo, documento sóbrio |
| Young Serif | Regular | Serifa robusta de título | Títulos |
| Gloock | Regular | Serifa de alto contraste | Títulos grandes de marca premium |
| Italiana | Regular | Serifa fina, elegante | Títulos de joia, moda, convite |
| DM Mono | Regular | Monoespaçada | Números em tabela, dado técnico |
| Archivo | Variável: peso de 100 a 900 e largura de 62 a 125 | Grotesca que vai de condensada pesada a texto aberto | Documentos da própria Orbe. Arquivo `Archivo-Variavel.ttf` |

## Pares de partida

Uma família ou duas. Se duas, bem diferentes entre si.

| Caráter | Título | Texto |
|---|---|---|
| Contemporâneo e direto | Bricolage Grotesque Bold | Instrument Sans |
| Claro e acolhedor (saúde) | Outfit Bold | Work Sans |
| Técnico (energia, indústria) | Big Shoulders Bold | Work Sans, números em DM Mono |
| Sóbrio (advocacia, financeiro) | Crimson Pro Bold | Crimson Pro, ou Work Sans em tabela |
| Editorial premium (imóveis, moda) | Gloock | Instrument Sans |
| Elegante (joias) | Italiana | Lora |
| Leitura longa (e-book) | Young Serif | Lora |
| Uma família só | Instrument Sans Bold | Instrument Sans |

Fonte do brandkit do cliente sempre vence, se o arquivo for fornecido.

Archivo é variável e se declara de outro jeito: `font-weight: 100 900; font-stretch: 62% 125%;` em um único `@font-face`. No uso, `font-stretch: 66%` com peso 850 dá o título condensado da Orbe.

Para declarar no CSS:

```css
@font-face { font-family: "Work Sans"; src: url("__FONTES__/WorkSans-Regular.ttf"); font-weight: 400; }
@font-face { font-family: "Work Sans"; src: url("__FONTES__/WorkSans-Italic.ttf"); font-weight: 400; font-style: italic; }
@font-face { font-family: "Work Sans"; src: url("__FONTES__/WorkSans-Bold.ttf"); font-weight: 700; }
```

## Escala

Parta do corpo do texto e multiplique por uma razão fixa. Poucos tamanhos, bem distantes.

| Papel | A4 (razão 1,25) | Peça 1080 px |
|---|---|---|
| Nota e rodapé | 8 a 8,5 pt | 24 a 28 px |
| Texto | 10 a 11 pt | 36 a 42 px |
| Abertura de seção | 13 a 14 pt | 44 a 48 px |
| Subtítulo | 13 a 16 pt | 56 a 64 px |
| Título de seção | 20 a 24 pt | 80 a 96 px |
| Título de página | 30 a 36 pt | 100 a 130 px |
| Capa | 48 a 72 pt | 120 a 180 px |

Em peça de rede social, nada abaixo de 24 px: é lido no celular, em tamanho reduzido.

## Medidas de texto

- **Largura da linha:** de 55 a 75 letras para texto corrido. Em A4, isso dá uma coluna de 120 a 150 mm no corpo 10,5 pt. Não deixe o texto correr de margem a margem.
- **Entrelinha:** 1,45 a 1,55 no texto, 1,0 a 1,15 nos títulos grandes. Serifa pede um pouco mais que sem serifa.
- **Espaço entre letras:** levemente negativo em títulos grandes (de −0,01 a −0,03 em). Zero no texto.
- **Alinhamento:** à esquerda. Justificado só em livro, com hifenização. Centralizado só em capa e fecho, e pouco.
- **Caixa alta:** para sigla. Título em caixa alta só se a marca usar.
- **Ênfase:** negrito para o que importa, com parcimônia. Itálico para obra e termo estrangeiro. Sublinhado só em link.
- **Viúvas e órfãs:** nenhuma linha sozinha no alto ou no pé da página. Nenhuma palavra sozinha na última linha de um título. `text-wrap: balance` nos títulos e `text-wrap: pretty` nos parágrafos ajudam.
- **Números:** alinhados à direita em tabela, com a mesma quantidade de casas. Vírgula decimal e ponto de milhar, como no Brasil. Unidade sempre.
- **Aspas e sinais:** aspas curvas, porcentagem colada ao número, R$ com espaço antes do valor.

## Grade em A4

| Elemento | Medida de partida |
|---|---|
| Margens | 20 a 25 mm nas laterais, 22 mm em cima, 24 mm embaixo |
| Coluna de texto | 120 a 150 mm |
| Colunas da grade | 12 colunas com calha de 4 a 5 mm, ou 2 e 3 colunas simples |
| Unidade de espaço | múltiplos de 1 mm; ritmo de 4, 8 e 12 mm entre blocos |
| Rodapé | nome do cliente à esquerda, número da página à direita, em 8 pt |

Uma grade assimétrica (texto em dois terços da largura, com a margem larga para notas, números e legendas) costuma dar mais caráter que a coluna única centralizada.

Espaço entre blocos comunica relação: o que é do mesmo grupo fica perto, o que é de outro grupo fica longe. Espaço igual entre tudo apaga a hierarquia.

## Grade em peça de rede social

| Formato | Tamanho | Margem segura |
|---|---|---|
| Feed e carrossel 4:5 | 1080 x 1350 px | 80 a 96 px nas laterais e no topo, 120 px embaixo |
| Quadrado | 1080 x 1080 px | 80 a 96 px |
| Stories e capa de Reels 9:16 | 1080 x 1920 px | cerca de 250 px em cima e 340 px embaixo livres de texto; conferir as zonas atuais no plugin `orbe-video` |

Na grade do perfil, a capa aparece cortada no centro. O título da capa fica na área central.

## Cor

- De 4 a 6 valores, cada um com função: papel, tinta, tinta suave, linha, marca e alerta.
- Proporção: cerca de 60% papel, 30% tinta e apoio, 10% marca. Página inteira na cor da marca é o elemento memorável, e não o padrão.
- Texto de leitura: contraste de pelo menos 4,5 para 1 com o fundo. Texto grande: pelo menos 3 para 1.
- Preto puro sobre branco puro em tela cansa em texto longo. Uma tinta muito escura da família da marca funciona melhor. Em impressão, preto.
- Cor nunca é o único jeito de dizer algo. Queda e alta levam também sinal ou palavra.
- Impressão em gráfica pede outro processo de cor (CMYK, sangria, marcas de corte). Este fluxo gera PDF para tela e impressão comum. Para gráfica, avise e envolva o designer.

## CSS de impressão: o essencial

```css
@page { size: A4; margin: 22mm 20mm 24mm; }
@page { @bottom-right { content: counter(page); } }   /* numeração */
@page capa { margin: 0; }                              /* página nomeada sem margem */
.capa { page: capa; break-after: page; }
html { print-color-adjust: exact; -webkit-print-color-adjust: exact; }  /* mantém fundos */
h2, h3 { break-after: avoid; }                         /* título não fica sozinho no pé */
.junto, tr, figure { break-inside: avoid; }            /* bloco não parte no meio */
thead { display: table-header-group; }                 /* cabeçalho repete a cada página */
.secao { break-before: page; }                         /* seção começa em página nova */
p { orphans: 3; widows: 3; }
```

- Unidades: mm e pt em documento, px em peça de rede social.
- Imagem sangrando a página: use a página nomeada sem margem.
- Variável CSS dentro de `@page` nem sempre é aceita para fonte e cor. Na base, a fonte e a cor do rodapé estão escritas direto; troque lá também.
- O texto do rodapé vem da variável `--rodape` em `:root`.
- Depois de qualquer mudança de conteúdo, gere e olhe de novo: a quebra de página muda.
