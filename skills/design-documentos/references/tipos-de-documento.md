# Tipos de documento

> Verificado em 22/12/2026 · v1.1 · volatilidade: baixa

Estrutura de partida para o que a Orbe mais entrega. A ordem das páginas segue a ordem das perguntas de quem lê. Corte o que não tiver conteúdo real.

"Página" vale para folha de PDF e para seção da página em HTML. Relatório, plano e estratégia saem em HTML por padrão; proposta, e-book e one-page saem em PDF.

## Proposta comercial

Lida pelo dono, muitas vezes no celular, às vezes encaminhada a um sócio que não esteve na reunião. De 6 a 10 páginas.

| Página | Conteúdo | Observação |
|---|---|---|
| Capa | Nome do cliente em destaque, "Proposta", data, Orbe | A proposta é sobre ele. O nome dele vem maior que o da agência |
| O que entendemos | O objetivo e o problema, nas palavras do cliente | Mostra que ouviu. Frases da reunião |
| O que vamos fazer | De 3 a 5 frentes, com o resultado esperado de cada uma | Sem jargão |
| Como funciona | Etapas dos primeiros 90 dias, em linha do tempo | Sequência real: numeração faz sentido aqui |
| O que você recebe | Entregas por mês, em tabela | Quantidade e formato |
| O que precisamos de você | Acessos, aprovações, gravações | Evita atrito depois |
| Investimento | Valor, o que inclui, o que não inclui, forma de pagamento, vigência | Uma página limpa. O valor não se esconde |
| Quem somos | Poucas linhas, provas reais, quem atende a conta | Depois do valor, e não antes |
| Próximos passos | O que acontece ao aceitar, com datas | CTA único |

Opções de plano: no máximo três, em colunas, com a recomendada marcada. Caso de outro cliente só com autorização e sem dado sensível.

## Relatório mensal

Lido em dois minutos. A primeira página responde tudo; as outras sustentam. De 4 a 8 páginas.

| Página | Conteúdo |
|---|---|
| Capa | Cliente, período, Orbe |
| O mês em uma página | Uma frase de leitura, de 3 a 4 números contra o mês anterior ou a linha de base, a decisão para o próximo mês |
| O que foi feito | Entregas, em tabela |
| O que os números dizem | Por frente (conteúdo, anúncios, atendimento, busca): o número, a comparação e o que significa |
| O que aprendemos | Testes: hipótese, resultado, decisão |
| Melhores peças | De 2 a 3 peças com imagem e o porquê |
| Próximo mês | De 3 a 5 ações com responsável e data |
| O que precisamos de você | Pendências do cliente |

Regras de número: sempre com comparação, período e fonte. Queda aparece com a mesma clareza que alta, e vem com explicação e ação. Métrica de vaidade não abre relatório. Dados de anúncio vêm do `meta-ads-orbe`.

## Apresentação

Projetada ou enviada. Formato 16:9 (`@page { size: 338.67mm 190.5mm; margin: 0 }`, que equivale a 1280 x 720 px).

- Uma ideia por tela. O título é a conclusão da tela.
- Texto mínimo de 18 pt quando projetada. Poucas linhas.
- Sequência: contexto, o que descobrimos, o que recomendamos, plano, o que precisamos decidir hoje.
- Tela de decisão no fim, com as opções.
- Versão para envio pode ter mais texto que a versão para falar. Diga qual está entregando.

## Diagnóstico

O achado vem antes do método. De 5 a 10 páginas.

1. Capa.
2. Leitura rápida: os três achados que mais importam.
3. Achados por prioridade, cada um com evidência (captura de tela ou dado), problema e correção.
4. Textos prontos (bio, títulos, mensagens).
5. Linha de base em tabela.
6. Plano: o que fazer em que ordem.

Captura de tela com moldura discreta e anotação apontando o trecho.

## Plano de conteúdo e calendário

1. Capa.
2. Estratégia em uma página: objetivo, pilares, mistura dos quatro tipos.
3. Calendário do mês em grade de semanas (paisagem costuma servir melhor: `@page { size: A4 landscape }`).
4. Peças detalhadas, uma por página ou meia página.
5. Lista de gravação.
6. Como vamos medir.

## E-book e material rico

Lido no celular na maioria das vezes. Considere página menor (A5 ou 148 x 210 mm) e corpo maior (12 pt), em coluna única.

1. Capa com título que promete um resultado específico.
2. Para quem é e o que a pessoa vai conseguir.
3. Sumário curto.
4. Capítulos curtos, cada um com abertura, conteúdo e um resumo ou exercício.
5. Página de autor com credencial.
6. Próximo passo com CTA.

Em nicho regulado, o conteúdo passa pelo filtro do conselho.

## One-page

Uma página que apresenta um serviço ou a empresa. Hierarquia rígida: título com o ganho, o que é, para quem, como funciona em três passos, prova, contato. Se não cabe com folga, tem texto demais.

## Carrossel e post estático

Parta de `assets/carrossel-base.html`. O texto vem da skill `criar-conteudo` (`carrosseis.md`).

- Um modelo visual por carrossel.
- Capa legível em miniatura, com o título na área central.
- Título de até 8 palavras e apoio de até 30 por slide.
- Margens seguras respeitadas, com a base livre.
- Mesmo cuidado de direção: a peça precisa parecer do cliente no meio do feed.
- Exportação em PNG com `--png --escala 2`.

## Capa de destaque, capa de Reels e peças pequenas

Mesmo fluxo, mudando o tamanho em `@page` e em `.slide`. Capa de destaque: símbolo ou palavra curta no centro, lida em círculo pequeno. Capa de Reels: 1080 x 1920 com o título dentro da área central 4:5.

## Documento interno da Orbe

Playbook, processo, ata. Mesmo padrão de acabamento, com o brandkit da agência. Mais texto e menos efeito: a prioridade é achar a informação.
