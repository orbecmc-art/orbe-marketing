# Direção visual

> Verificado em 07/12/2026 · v1.0 · volatilidade: média (os padrões que denunciam design gerado mudam com as ferramentas)

## De onde vem uma direção

Do assunto. O setor do cliente, os materiais com que ele trabalha, o lugar onde atende e as palavras do nicho são a fonte das escolhas visuais. Um relatório para uma indústria de argamassa e uma proposta para uma joalheria não podem sair da mesma gaveta.

Três perguntas antes de escolher qualquer cor:

1. **Qual é o mundo material do cliente?** Concreto e saco de papel kraft. Ouro e veludo. Jaleco e luz fria. Telhado e sol.
2. **Como o cliente final deve se sentir ao abrir?** Seguro, desejando, bem informado, com pressa de fechar.
3. **O que este documento faz?** Vende, presta contas, ensina, apresenta.

Escreva a direção em uma frase que outra pessoa conseguiria executar. Boa: "Caderno técnico de obra: grade rígida, números grandes, cinza de cimento e um amarelo de sinalização." Ruim: "Moderno, clean e profissional."

## Uma direção só

Não misture duas ideias. Escolhida a direção, tudo obedece: fonte, cor, espaçamento, tipo de imagem, tom do texto. Na dúvida entre duas, monte a capa e uma página interna de cada e escolha olhando.

## O elemento memorável

Um documento tem uma coisa ousada. Exemplos:

- Um título enorme na capa, ocupando metade da página.
- Um número gigante abrindo o relatório.
- Uma cor chapada em página inteira.
- Uma foto real sangrando a página.
- Uma grade incomum (coluna estreita de notas ao lado do texto).

Todo o resto fica disciplinado e silencioso. Dois elementos ousados brigam.

## Quando há brandkit

O `brandkit-<cliente>.md` manda em cor, fonte, logo e tom. Copie a seção de tokens para o `:root`, use só os pares de cor que ele lista como legíveis e pegue o arquivo de logo na tabela "qual usar". A direção trabalha dentro dele: escolhe proporção das cores, escala tipográfica, grade, tipo de imagem e o elemento memorável. Marca com paleta ampla pede escolha: uma cor dominante, uma de apoio, o resto em pontos pequenos.

Sem o arquivo da fonte do brandkit, escolha em `assets/fontes` a família mais próxima em caráter, diga qual foi a troca e peça o arquivo.

## Quando não há brandkit

Faça o brandkit antes do documento: a skill `brand-kit`, no modo regras, mede as cores nos arquivos de logo, calcula o contraste e escreve o arquivo que todo documento seguinte vai seguir. Se não houver tempo nem arquivo, tire as cores do que existe (a fachada, a embalagem, o uniforme, o feed do Instagram, o logo): uma cor de marca, uma tinta escura, um papel, um cinza de apoio. Registre a escolha como proposta no brandkit do cliente para o próximo documento sair igual.

## Padrões que denunciam design gerado

São padrões legítimos em algum contexto. O problema é aparecerem em todo lugar, como padrão e não como escolha. Evite quando o pedido e o brandkit não os exigem:

1. Fundo creme com serifa de alto contraste e destaque em terracota.
2. Fundo quase preto com um único destaque em verde ácido ou vermelhão.
3. Página de jornal: fios finos, cantos retos, colunas densas, tudo sem motivo.
4. O kit de cartões: conteúdo picado em cartões iguais de canto arredondado, mesma sombra cinza em todos, degradê de enfeite.
5. Etiqueta em caixa alta e espaçada acima de todo título.
6. Informações em linha separadas por ponto no meio.
7. Numeração 01, 02, 03 em coisas que não são sequência.
8. Uma palavra do título em itálico ou em outra cor.
9. Seta depois de todo link e botão.
10. Fonte monoespaçada em todo rótulo pequeno.
11. Ícone genérico em cada tópico e emoji como marcador.
12. Degradê roxo e azul, vidro fosco, brilho.
13. Número grande com rótulo pequeno e três estatísticas embaixo como abertura automática.
14. Foto de banco com gente sorrindo para o computador.

Para calibrar: imagine o mesmo pedido para outro cliente de outro nicho. Se o resultado seria quase igual, a direção ainda não é deste cliente.

## Estrutura é informação

Fio, borda, número, etiqueta e caixa existem para dizer algo sobre o conteúdo. Número marca sequência. Caixa separa o que é de outra natureza (um aviso, um exemplo). Fio separa grupos. Se o elemento não informa, sai.

## Disciplina de conteúdo

- Uma página, uma ideia principal.
- Título que afirma. "As conversas quase dobraram" vence "Resultados".
- Texto curto. O que não cabe com folga vai para outra página ou sai.
- Tabela para comparar, gráfico para tendência, número grande para um fato só.
- Nada de página de enchimento (agenda, "obrigado", divisória vazia) em documento curto.

## Direções de partida por nicho

Pontos de partida para discutir, e não receitas. Cada cliente desvia a partir daí.

| Nicho | Caminho | Cuidado |
|---|---|---|
| Clínica médica e estética | Claro, preciso, calmo. Muito branco, uma cor fria ou neutra quente, fotos reais do espaço e da equipe | Não parecer hospital nem spa genérico. Sem rosa-bebê automático |
| Joias | Catálogo: respiro grande, foto do produto como protagonista, tipografia fina e pouca | Dourado em degradê e fundo preto brilhante barateiam |
| Moda e calçados | Editorial: foto grande, texto pequeno, grade solta | Legibilidade do preço e do CTA |
| Imóveis de alto padrão | Livro de arquitetura: planta, foto ampla, números do imóvel bem compostos | Evitar azul-marinho com dourado de sempre |
| Energia solar e indústria | Documento técnico bem cuidado: grade rígida, números, diagramas, cor de sinalização | Não parecer panfleto de promoção |
| Advocacia | Sóbrio e tipográfico: boa serifa, margens largas, nenhuma imagem decorativa | A regra da OAB pede discrição. Sem balança e martelo |
| Crédito e financeiro | Claro e direto: tabela bem feita, condição visível, linguagem simples | Não parecer golpe: sem urgência visual e sem selo falso |
| Alimentação | Cor e foto real do produto, tipografia com personalidade | Foto ruim de comida derruba tudo. Melhor sem foto que com foto fraca |
| A própria Orbe | Seguir o brandkit da agência: verdes, ponto âmbar, Archivo | Tokens em `../../brand-kit/references/exemplo-brandkit-orbe.md` |

## Dois pedidos de referência

Quando o cliente ou a equipe mandarem uma referência visual, descreva o que nela funciona (grade, escala, proporção de cor, tipo de imagem) e aplique esses princípios com a marca do cliente. Copiar o layout de outra marca não é direção.

## Atribuição

Processo de plano, crítica e construção e a lista de padrões genéricos adaptam frontend-design, de anthropics/skills (Apache 2.0). A regra de uma direção só e a disciplina de conteúdo adaptam Ilm-Alan/frontend-design (MIT). Segunda passada e padrão de acabamento vêm de canvas-design, de anthropics/skills (Apache 2.0). Direções por nicho são da Orbe.
