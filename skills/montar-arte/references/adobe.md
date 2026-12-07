# Photoshop, Illustrator e a conexão com a Adobe

> Verificado em 07/12/2026 · v1.0 · volatilidade: alta

Marcas de origem: [P] fonte primária, [S] secundária, [C] leitura da casa, [NC] não conferido na prática.

## O que existe hoje para o Claude trabalhar com a Adobe

| Caminho | O que é | Serve para montar arte de cliente? |
|---|---|---|
| Script gerado pela ficha | `montar_arte.py --jsx` escreve um script que o próprio Photoshop executa | **Sim. É a rota recomendada** para quem tem Photoshop |
| Conector da Adobe no Claude | Plugin instalado em Customize > Plugins, com ferramentas de Express, Firefly, Photoshop, Illustrator, Acrobat e outras, rodando na nuvem da Adobe [P] | Para retoque, corte, fundo e modelo do Express. A página da Adobe não descreve edição de PSD em camadas no programa instalado e avisa que nem todo recurso de cada app está lá [P] |
| MCP local da Adobe | Anunciado no Adobe MAX 2026: agentes operando os arquivos nativos de Photoshop, Illustrator, Premiere e After Effects no computador, com camadas e vetores editáveis [S] | Ainda não. Beta fechado previsto para o início de 2027 [S] |
| Projetos da comunidade | adb-mcp (plugin UXP, proxy e servidor MCP) e outros "photoshop-mcp" | Só para teste. O adb-mcp se descreve como prova de conceito e sem apoio da Adobe, e a instalação tem várias partes [P] |
| Operar a tela | O Claude clica e digita no Photoshop por captura de tela | Último recurso. É o caminho mais lento e mais caro em conversa |

Quando o MCP local da Adobe abrir, ele tende a virar a rota 2. Até lá, o script resolve sem depender de conexão.

## Rota do Photoshop, por script

1. Escreva a ficha com `fonte_postscript` em cada camada de texto (ver `ficha-de-montagem.md`).
2. Rode `python3 <skill>/scripts/montar_arte.py ficha.json --jsx`. Saem o PNG de gabarito, o HTML e o arquivo `.jsx`.
3. A pessoa abre o Photoshop e vai em **Arquivo > Scripts > Procurar**, escolhe o `.jsx` e espera a mensagem de conclusão.
4. O script cria o documento no tamanho da ficha, em RGB e 72 ppi, coloca imagem e logo como objeto inteligente a partir do arquivo original, desenha as formas, cria uma camada de texto editável para cada texto e salva o PSD na pasta da ficha.
5. A pessoa confere em 100%, comparando com o PNG de gabarito, e ajusta o que quiser. A logo continua sendo o arquivo original dentro do objeto inteligente.

O que observar:

- **As fontes precisam estar instaladas** no computador de quem roda o script. Fonte que falta aparece no aviso final, e o texto fica na fonte padrão do Photoshop.
- **Os caminhos são do computador onde a ficha foi processada.** Rode o `montar_arte.py` na mesma máquina do Photoshop, ou a pasta da peça precisa estar no mesmo caminho.
- **A quebra de linha pode variar um pouco** em relação ao PNG de gabarito, porque o Photoshop compõe texto com outro motor. Confira o título.
- `[NC]` O script foi gerado e teve a sintaxe conferida, mas ainda não rodou em um Photoshop da equipe. O primeiro uso é teste: confira posição, fonte e tamanho e avise o que sair diferente.
- O script usa ExtendScript, a linguagem de automação antiga do Photoshop, que continua aceita em Arquivo > Scripts. `[NC]` Se uma versão futura deixar de aceitar, a troca é por um plugin UXP.

## Illustrator

Não há script gerado para o Illustrator nesta versão. Para peça vetorial (logo, ícone, impresso):

1. Rode a rota direta para ter o PNG de gabarito e a ficha.
2. No Illustrator, crie a prancheta no tamanho da ficha, coloque a imagem com **Arquivo > Inserir** (vinculada), a logo em SVG ou AI original, e digite os textos com a fonte da marca nas posições da ficha.
3. Exporte por **Exportar para telas**, no tamanho exato.

Para post de rede social, Photoshop ou a rota direta resolvem melhor. Illustrator entra quando a entrega é vetor ou impressão.

## Licença: uma assinatura, uma pessoa

- A conta individual da Adobe é para uma pessoa só e não pode ser compartilhada [P].
- Ela pode ficar ativa em até dois computadores, mas os apps só podem ser usados em um por vez. Um terceiro computador exige desativar um dos outros [P].
- Para mais de uma pessoa, a Adobe indica o plano para equipes, com uma licença por membro [P].
- Se a Adobe detectar compartilhamento, pode exigir troca de senha e derrubar os logins ativos [P].

Na prática: uma assinatura individual atende uma pessoa da equipe. As outras usam a rota direta ou o PhotoCraft, que não têm custo de licença, e a peça sai igual porque a ficha é a mesma.

## Fontes

- Página do conector da Adobe para o Claude: https://www.adobe.com/adobe-connectors/adobe-for-claude.html (lida em 07/12/2026)
- Regra de compartilhamento de conta da Adobe: https://www.adobe.com/genuine/ic-as-o-v3-0-lp.html (lida em 07/12/2026)
- MCP local anunciado no MAX 2026: https://www.gadgetguy.com.au/adobe-max-2026-adobes-creative-tools-are-breaking-out-of-their-apps/ e https://www.tweaktown.com/news/114648/adobe-takes-on-open-source-tools-by-letting-ai-agents-control-photoshop-itself/index.html
- adb-mcp: https://github.com/mikechambers/adb-mcp
