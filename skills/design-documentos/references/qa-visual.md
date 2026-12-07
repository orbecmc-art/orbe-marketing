# Revisão visual

> Verificado em 07/12/2026 · v1.0 · volatilidade: baixa

O script `conferir_pdf.py` acha erro mecânico. O que decide a qualidade é olhar cada página. Abra todas as prévias em PNG, uma a uma, e passe esta lista. Em documento longo, olhe também a miniatura de todas juntas para ver o ritmo.

## 1. Erros que reprovam

- [ ] Texto cortado, vazando da página ou da caixa.
- [ ] Texto sobre texto ou sobre imagem sem contraste.
- [ ] Página em branco ou com uma linha só, sobra de quebra.
- [ ] Título sozinho no pé da página, com o conteúdo na seguinte.
- [ ] Tabela ou bloco partido no meio de um jeito que atrapalha a leitura.
- [ ] Fonte errada: caractere com outra cara, acento deslocado, quadradinho no lugar de letra.
- [ ] Imagem esticada, pixelada ou faltando.
- [ ] Conteúdo de exemplo, marcação `[FALTA]` ou `[SUPOSIÇÃO]`, ou texto de preenchimento.
- [ ] Fundo colorido que não saiu no PDF.
- [ ] Erro de português, nome do cliente errado, data errada.

## 2. Hierarquia

- [ ] Em cada página dá para dizer o que é lido primeiro, segundo e terceiro.
- [ ] Os títulos, lidos em sequência, contam a história do documento.
- [ ] No máximo três tamanhos de texto por página.
- [ ] Um único ponto de destaque por página.

## 3. Alinhamento e espaço

- [ ] Tudo parte das mesmas margens. Nada "quase alinhado".
- [ ] Espaço maior entre grupos que dentro dos grupos.
- [ ] Margens iguais em todas as páginas.
- [ ] Respiro em volta de títulos, imagens e tabelas.
- [ ] Nenhuma página abarrotada. Se está apertado, tem conteúdo demais.

## 4. Tipografia

- [ ] Linha de texto com 55 a 75 letras.
- [ ] Nenhuma palavra sozinha na última linha de título.
- [ ] Nenhuma linha órfã no alto ou no pé.
- [ ] Números de tabela alinhados à direita, com unidade.
- [ ] Aspas curvas, vírgula decimal, R$ e % no padrão brasileiro.
- [ ] Sem negrito simulado nem itálico simulado (peso que não existe na pasta de fontes).

## 5. Cor e imagem

- [ ] Texto legível em todos os fundos.
- [ ] Cor da marca usada com função, e não espalhada.
- [ ] Vermelho só em queda ou risco.
- [ ] Fotos reais, com a mesma temperatura de cor entre si.
- [ ] Logo sem distorção, com respiro, na versão certa para o fundo.

## 6. Conteúdo

- [ ] Todo número com período e fonte.
- [ ] Nenhuma promessa que o nicho não permite.
- [ ] Nenhum dado de outro cliente.
- [ ] Texto passou em `escrita-humana.md`.
- [ ] O documento termina com o próximo passo.

## 7. Teste do genérico

- [ ] Trocando o logo, isso serviria para outro cliente? Se sim, falta direção.
- [ ] Algum item da lista de padrões genéricos de `direcao-visual.md` entrou sem ser escolha?
- [ ] Qual é o elemento memorável? Se não dá para apontar, não tem.
- [ ] Tire um elemento decorativo. Fez falta?
- [ ] Passou pelos dez sinais de peça e imagem de `../../metodo-orbe/references/vicios-de-ia.md`?
- [ ] Peça de rede social: pelo menos 40% de área vazia ou quieta, um herói, um título, uma linha de apoio e uma assinatura, como pede a skill `arte`?

## 8. Uso real

- [ ] Primeira página funciona como miniatura no WhatsApp.
- [ ] Legível no celular sem aproximar (peças e documentos lidos no celular).
- [ ] Arquivo leve o bastante para enviar.
- [ ] Nome do arquivo no padrão.
- [ ] Propriedades do PDF: o título do documento vem do `<title>` do HTML. Preencha.

## Problemas comuns do Chrome em impressão

| Sintoma | Causa provável | Correção |
|---|---|---|
| Fonte de sistema no lugar da escolhida | Caminho da fonte errado ou `__FONTES__` não substituído | Rodar pelo script; conferir o nome do arquivo em `@font-face` |
| Negrito borrado | Peso pedido não existe na pasta | Usar só Regular (400) e Bold (700) disponíveis |
| Fundo ou cor sumindo | Falta `print-color-adjust: exact` | Manter a regra em `html` |
| Página em branco no fim | `break-after: page` no último elemento, ou altura fixa maior que a página | Tirar a quebra do último bloco; conferir alturas |
| Página em branco depois da capa | Capa com altura maior que a página | `height: 297mm` exato e `box-sizing: border-box` |
| Conteúdo cortado à direita | Elemento com largura fixa maior que a área útil | Largura em porcentagem ou `max-width: 100%` |
| Tabela cortando linha ao meio | Falta `break-inside: avoid` em `tr` | Já está na base; manter |
| Imagem não aparece | Caminho relativo errado ou imagem remota bloqueada | Imagem local, na mesma pasta do HTML |
| Rodapé com fonte errada | Variável CSS dentro de `@page` | Escrever a fonte e a cor direto na regra `@page` |
| PNG com um pixel a mais | Arredondamento do tamanho da página | O script usa o tamanho declarado em `@page`; declarar em px |
| `flex` ou `grid` quebrando estranho entre páginas | Contêiner flexível atravessando a quebra | Evitar grade que atravessa páginas; quebrar em blocos por página |
| Sombra e desfoque pesados ou serrilhados | Efeito rasterizado na impressão | Evitar sombra e desfoque em documento |

## Segunda passada

Depois de corrigir tudo, uma passada só de refinamento, sem acrescentar nada:

1. Aperte ou solte o espaço onde o olho tropeça.
2. Ajuste a quebra de linha dos títulos.
3. Confira o alinhamento dos elementos que quase se tocam.
4. Reduza o que grita sem motivo.
5. Tire um enfeite.

Gere e olhe de novo. Só então entregue.
