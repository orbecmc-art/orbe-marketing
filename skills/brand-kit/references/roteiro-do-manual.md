# Roteiro do manual, página a página

> Verificado em 07/12/2026 · v1.0 · volatilidade: baixa

A referência é o brandkit da própria Orbe: 28 páginas em 16:9, feito com a skill "Brandkit Completo". A folha de contato está em `assets/referencia-manual-orbe.jpg`. O que se aproveita é a arquitetura: a ordem, a alternância entre página que explica e página que aplica, a hierarquia e o respiro. Nada da identidade da Orbe (verde, ponto âmbar, monograma, frases, retratos) passa para outro cliente.

## A lógica da sequência

O manual anda em cinco blocos. Quem apresenta vai do porquê ao arquivo; quem usa abre direto no bloco que precisa.

| Bloco | Páginas | Pergunta que responde |
|---|---|---|
| A. Quem é a marca | 1 a 6 | O que ela defende e como fala |
| B. A assinatura | 7 a 9 | Qual logo usar e como proteger |
| C. O sistema | 10 a 16 | Cor, letra, elementos, grade e foto |
| D. A marca em uso | 17 a 24 | Como fica no digital, nas redes, no vídeo e no físico |
| E. Para produzir | 25 a 28 | O que não fazer, formatos e arquivos |

Ritmo: nunca três páginas de regra seguidas sem uma de aplicação. Fundo escuro e fundo claro se alternam para o PDF não cansar. Cada página tem uma etiqueta pequena com o nome da seção, um título que diz algo e, no máximo, três blocos de informação.

## As 28 páginas

| # | Página | O que mostra | O que varia por cliente |
|---|---|---|---|
| 1 | Capa | Logo sobre imagem ou cor da marca, "Identidade visual e verbal", ano | Imagem real do cliente. Sem foto boa, cor chapada |
| 2 | Ideia central | A frase que resume a marca, em tamanho de cartaz, e uma linha de apoio | A frase precisa existir no briefing ou ser aprovada. Não criar slogan por conta própria |
| 3 | A marca | Título, um parágrafo curto de quem ela é, foto de pessoas ou do lugar | Foto real. Texto sem história inventada |
| 4 | Essência e posicionamento | Título grande, parágrafo, três colunas: o que a marca enxerga, como pensa, com quem conversa | Os três rótulos podem mudar: problema, jeito, público |
| 5 | Personalidade | Título e de três a quatro traços, cada um com definição de uma linha | Ver `voz-e-escrita.md` |
| 6 | Tom de voz | Três contextos, cada um com frase de exemplo e nota. Linha final de "evitar" | Contextos do negócio: conteúdo, venda, atendimento, ou os que fizerem sentido |
| 7 | A assinatura | A logo sozinha, grande, no fundo principal, com uma linha sobre o desenho | Só o arquivo oficial |
| 8 | Versões da logo | Quadrantes: cada versão oficial no fundo em que funciona | Quantos quadrantes a marca tiver. Não criar monograma para preencher |
| 9 | Respiro e redução | Área de proteção desenhada, largura mínima em px e mm de cada versão | Medida do manual do cliente. Sem ela, proposta marcada como proposta |
| 10 | Paleta | Amostras com nome, HEX e RGB. Cores técnicas em linha separada | CMYK e Pantone só com fonte |
| 11 | Cor em uso | Barra de proporção, exemplos de botão e chamada, contrastes medidos, par a evitar | Números do `scripts/inventario_marca.py` |
| 12 | Tipografia | Nome da família, "Aa" grande, alfabeto com acentos e números, pesos e entrelinhas | Fonte com licença. Alternativa declarada |
| 13 | Tipografia em uso | Um título real aplicado, a hierarquia em três níveis, a regra de quebra de linha | Frase real da marca |
| 14 | Elementos gráficos | Os elementos próprios da identidade e a regra de cada um | Só o que deriva da identidade. Marca sem elemento próprio: página sai |
| 15 | Grade e composição | Grade sobre uma peça, base de espaçamento, margens por formato | Margem de 5 a 8% como ponto de partida |
| 16 | Direção fotográfica | Uma foto de referência e quatro regras curtas: luz, pele, câmera, fundo | Foto real ou conceitual, com a legenda "imagem conceitual" quando for gerada |
| 17 | Aplicação digital | Site ou página de captura com a marca aplicada | Canal principal do cliente: site, loja, link da bio |
| 18 | Redes sociais | Três posts 4:5 preenchidos, com assuntos diferentes | Assuntos dos pilares de conteúdo |
| 19 | Conteúdo editorial | Um carrossel curto em sequência, com a lógica dos quadros | Estrutura de `../../criar-conteudo/references/carrosseis.md` |
| 20 | Vídeo e vertical | Quadro 9:16 com faixa de nome, legenda e área livre para a interface | Cartela final com logo e convite |
| 21 | Peça física | Mockup de papelaria, embalagem ou uniforme | Só o que o negócio usa |
| 22 | Material de relacionamento | Cartão, etiqueta ou tag com medidas reais e sangria | Dados reais ou campo marcado como substituível |
| 23 | Documentos comerciais | Capa e página interna de proposta ou relatório | Segue `../../design-documentos/references/tipos-de-documento.md` |
| 24 | Ambiente | Fachada, recepção, sinalização ou veículo | Sai quando o cliente não tem ponto físico |
| 25 | Integridade da marca | Seis quadros de uso incorreto, cada um com o erro mostrado e nomeado | Erros que o cliente já cometeu entram primeiro |
| 26 | Parâmetros de produção | Tabela: digital, social, impressão, apresentação | Formatos que o cliente usa |
| 27 | Arquivos da marca | O que o pacote contém, qual arquivo usar em cada situação, o que é conceitual | Lista real do pacote entregue |
| 28 | Fecho | Logo e assinatura da marca | |

## Versão enxuta

Cliente pequeno, sem ponto físico ou com pouco material, não precisa de 28 páginas. A versão de 12 cobre o que o dia a dia exige:

1. Capa
2. Ideia central e essência (páginas 2 e 4 fundidas)
3. Personalidade
4. Tom de voz
5. Logo e versões
6. Respiro, redução e usos incorretos
7. Paleta e cor em uso
8. Tipografia
9. Direção fotográfica
10. Redes sociais
11. Vídeo e vertical
12. Arquivos e produção

Nunca corte voz, cor em uso e usos incorretos: são as três páginas que mais evitam retrabalho.

## Como cada página é escrita

- **Etiqueta:** o nome da seção, pequeno, no canto. Sempre no mesmo lugar.
- **Título:** uma afirmação sobre a marca, e não o nome do assunto. "Verde em primeiro plano" no lugar de "Paleta de cores". "Respiro e redução" no lugar de "Regras de uso".
- **Texto:** frases curtas, no tom da própria marca. O manual é a primeira peça escrita na voz que ele define.
- **Número e medida:** com unidade e, quando for proposta, com a palavra "proposta".
- **Rodapé:** marca, "identidade visual e verbal", versão. O número da versão muda em toda página quando o manual é revisado.

## O que avisar dentro do manual

A página de arquivos (27) carrega três avisos, quando valerem:

1. De onde veio a base: brandkit anterior, logos atuais, ajustes aprovados.
2. O que é diretriz nova proposta neste guia (voz, grade, mínimos) e ainda depende de aprovação.
3. Que fotografias, ambientes e mockups são conceituais, gerados ou montados, e não representam equipe, clientes ou instalações reais.

## Revisão de um manual pronto

Para trocar só textos, entregue antes uma lista de alterações e peça aprovação:

| Página | Seção | Campo | Atual | Novo |
|---|---|---|---|---|

Regras da revisão: alterar somente o que está na lista; manter layout, fontes, pesos, tamanhos, cores, margens e posição; se o texto novo não couber, ajustar a quebra de linha e nunca reduzir a fonte; não mexer no texto que está dentro de imagens e mockups; subir o número da versão na capa, no rodapé e no nome do arquivo; fechar com um checklist de conferência página a página.

---

Estrutura observada no brandkit da Orbe (09/2026) e na revisão 1.0 para 1.1 do brandkit da Orbe Ligare. Ambos são materiais da própria Orbe.
