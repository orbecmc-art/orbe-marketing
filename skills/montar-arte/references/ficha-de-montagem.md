# Ficha de montagem

> Verificado em 07/12/2026 · v1.0 · volatilidade: baixa

A ficha descreve a peça camada por camada. É um arquivo JSON, salvo na mesma pasta dos arquivos que ela cita (imagem, logo, fontes). Uma ficha serve a todas as rotas: o script lê direto, e no PhotoCraft, no Canva e no Figma ela é o roteiro do que criar.

Medidas em pixels, a partir do canto superior esquerdo. A primeira camada da lista fica embaixo.

## Exemplo

```json
{
  "cliente": "clinica-aurora",
  "peca": "post-agenda-janeiro",
  "formato": { "largura": 1080, "altura": 1350 },
  "area_segura": { "topo": 88, "esquerda": 88, "direita": 88, "base": 120 },
  "fundo": { "cor": "#064434" },
  "camadas": [
    { "tipo": "imagem", "nome": "fundo", "arquivo": "fundo.png",
      "x": 0, "y": 0, "largura": 1080, "altura": 1350, "ajuste": "cobrir" },
    { "tipo": "forma", "nome": "pelicula", "x": 0, "y": 780, "largura": 1080, "altura": 570,
      "cor": "#000000", "opacidade": 0.28 },
    { "tipo": "texto", "nome": "titulo", "texto": "Agenda de janeiro\naberta",
      "fonte": "Archivo", "fonte_postscript": "Archivo-Bold", "arquivo_fonte": "fontes/Archivo-Variavel.ttf",
      "peso": 700, "tamanho": 92, "entrelinha": 1.04, "espacamento": -0.015,
      "cor": "#FFFFFF", "x": 88, "y": 820, "largura": 904, "alinhamento": "esquerda" },
    { "tipo": "logo", "nome": "logo", "arquivo": "logo-branca.png", "x": 88, "y": 88, "largura": 240 }
  ]
}
```

O cliente do exemplo é fictício.

## Campos

**Da peça**

| Campo | Obrigatório | O que é |
|---|---|---|
| `cliente`, `peca` | não | Nomes sem espaço. `peca` vira o nome dos arquivos de saída |
| `formato.largura`, `formato.altura` | sim | Tamanho final, em pixels inteiros |
| `area_segura` | não | Margens em pixels (`topo`, `esquerda`, `direita`, `base`). Texto e logo fora dela geram aviso |
| `fundo.cor` | não | Cor atrás de tudo, em hex. Padrão: branco |

**De toda camada:** `tipo` (imagem, logo, texto ou forma), `nome`, `x`, `y` e, se quiser, `opacidade` de 0 a 1.

| Tipo | Campos próprios | Regra |
|---|---|---|
| imagem | `arquivo`, `largura`, `altura`, `ajuste` (cobrir ou conter) | A moldura é largura por altura. Cobrir preenche a moldura e corta a sobra; conter mostra a imagem inteira. Nunca distorce |
| logo | `arquivo`, `largura` | Só a largura. A altura segue a proporção do arquivo. Passar `altura` é erro |
| forma | `largura`, `altura`, `cor`, `raio` | Retângulo de cor: película, faixa, botão |
| texto | `texto`, `fonte`, `arquivo_fonte`, `peso`, `tamanho`, `entrelinha`, `espacamento`, `cor`, `largura`, `altura`, `alinhamento`, `caixa_alta`, `fonte_postscript` | Ver abaixo |

**Do texto**

- `texto`: quebra de linha com `\n`. Sem quebra, o texto quebra sozinho na `largura`.
- `arquivo_fonte`: caminho do `.ttf` ou `.otf` da marca. Sem ele, o texto só sai certo se a fonte estiver instalada no computador, e o script avisa.
- `peso`: 400 para regular, 700 para negrito. Fonte variável aceita qualquer peso da faixa dela.
- `entrelinha`: multiplicador do tamanho. Título costuma ficar entre 1,0 e 1,1; texto de apoio entre 1,25 e 1,4.
- `espacamento`: em fração do tamanho. Título grande aceita de 0 a -0,02.
- `altura`: opcional. Com ela, texto que passar da caixa é cortado e gera aviso.
- `alinhamento`: esquerda, centro ou direita.
- `fonte_postscript`: o nome que o Photoshop usa para a fonte, como `Archivo-Bold`. Só é preciso na rota do Photoshop. Descubra abrindo o arquivo da fonte no Catálogo de Fontes do Mac (campo "Nome PostScript") ou com `fc-scan --format "%{postscriptname}\n" arquivo.ttf`.

## Tamanhos de partida

Confira com o brandkit do cliente e com `../../brand-kit/references/entregaveis-e-qa.md`, que mandam quando houver diferença.

| Peça | Tamanho | Área segura de partida |
|---|---|---|
| Post e carrossel 4:5 | 1080 x 1350 | 88 nas laterais e no topo, 120 na base |
| Post quadrado 1:1 | 1080 x 1080 | 80 em todos os lados |
| Stories e capa de Reels 9:16 | 1080 x 1920 | 250 no topo, 340 na base, 80 nas laterais |
| Capa de Reels vista no feed | 1080 x 1920 | O essencial dentro do miolo 1080 x 1350, centralizado |
| Anúncio 1,91:1 | 1200 x 628 | 60 em todos os lados |

`[C]` Leitura da casa. As margens de stories acompanham a interface do Instagram, que muda: a referência viva é `../../metodo-orbe/references/estado-do-mercado.md`.

## Como decidir posição e tamanho

1. **Ache a zona calma da imagem.** O texto vai onde a imagem tem menos detalhe. Se não há zona calma, entra película ou faixa.
2. **Uma hierarquia só.** Um título, um apoio, no máximo um CTA. O título ocupa entre um terço e metade da largura útil em duas ou três linhas.
3. **Alinhe pelo mesmo eixo.** Texto e logo dividem a mesma margem esquerda ou o mesmo centro.
4. **Logo pequena e firme.** Largura entre 15% e 25% da peça, nunca abaixo da largura mínima do brandkit, com a área de proteção livre.
5. **Deixe respiro.** Se a peça parece cheia, tire um elemento antes de diminuir a fonte.

## O que o script confere

| Aviso | O que fazer |
|---|---|
| A logo será mostrada maior que o arquivo | Pedir o arquivo maior ou o SVG. Não ampliar |
| O texto não cabe na caixa | Encurtar o texto com quem aprovou, ou rever tamanho e caixa |
| A fonte pedida não carregou | Conferir `arquivo_fonte` e o nome em `fonte` |
| Camada fora da área segura ou da borda | Reposicionar |
| Sem `arquivo_fonte` | Pedir o arquivo da fonte da marca |

## Modelo do cliente

Peça aprovada vira modelo. Guarde em `modelos/<cliente>/`:

- a ficha, com nome que diga o formato e o tipo (`post-4x5-agenda.json`);
- a logo e as fontes que ela cita;
- uma imagem de exemplo.

Para a próxima peça, copie a ficha, troque `arquivo` da imagem e os campos `texto`, e rode de novo. Posição, fonte, cor e logo não mudam: é o que mantém a marca igual de uma pessoa da equipe para outra.
