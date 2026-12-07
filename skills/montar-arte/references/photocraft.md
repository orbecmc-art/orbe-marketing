# PhotoCraft

> Verificado em 07/12/2026 · v1.0 · volatilidade: alta

Marcas de origem: [P] fonte primária (README do projeto), [S] secundária, [NC] não conferido na prática.

## O que é

Editor de imagem de código aberto, feito em Rust, que reimplementa o Photoshop. Repositório: https://github.com/storytold/photocraft. Licença MIT ou Apache 2.0, sem conta e sem assinatura [P]. Roda em macOS, Windows e Linux [P].

| Ponto | Situação |
|---|---|
| Maturidade | **Alfa inicial.** O próprio projeto diz que ainda não substitui o Photoshop no trabalho profissional do dia a dia [P] |
| Camadas | Grupos, máscaras, ajustes, objetos inteligentes, estilos de camada, 27 modos de mesclagem [P] |
| Texto | Camada de texto de ponto e de parágrafo, editável, com fonte, peso, tamanho, entrelinha, espaçamento e cor. O projeto lista "profundidade em tipografia" entre as lacunas [P] |
| Arquivos | Abre e salva PSD, PSB, TIFF em camadas e o formato próprio. Exporta PNG, JPEG, WebP e outros [P] |
| Automação | Linha de comando `photocraft-cli` com `run`, `batch` e `mcp`. O servidor MCP expõe os mesmos comandos da interface [P] |

## Quando vale

- Quer arquivo em camadas (PSD) e não tem licença da Adobe naquele computador.
- Quer que o Claude monte a peça sozinho, por comando, sem operar tela.
- Aceita conferir tudo, porque o programa está em alfa.

Quando não vale: a peça só precisa sair em PNG. A rota direta faz isso em segundos, com menos passos e sem instalar nada.

## Instalar e conectar

Instalar programa no computador de alguém pede o sim da pessoa, em caixa.

1. Baixe o pacote da página de versões do repositório. No Mac, há o DMG do aplicativo e um ZIP separado com a linha de comando [P]. Confira o arquivo com o `SHA256SUMS.txt` da versão [S].
2. Ponha o `photocraft-cli` em uma pasta do PATH. No Windows, o instalador deixa o programa fora do PATH e é preciso usar o caminho completo [S].
3. Crie duas pastas de trabalho, uma de entrada e uma de saída. O servidor só lê e grava dentro delas [S].
4. No Claude Code, registre o servidor [S]:

```bash
claude mcp add photocraft -- photocraft-cli mcp \
  --automation-read-root ~/artes/entrada \
  --automation-write-root ~/artes/saida
```

5. Confira com `claude mcp list`.

`[NC]` Os passos 2 a 4 vêm de um guia de terceiros e não foram rodados pela Orbe. Na primeira instalação, confira `photocraft-cli --help` e `photocraft-cli mcp --help` e corrija este arquivo se algo tiver mudado.

## Montar seguindo a ficha

Ferramentas do servidor citadas no guia de terceiros [S]: `doc_new`, `doc_open`, `doc_place`, `doc_save`, `doc_export`, `doc_inspect`, `render_preview`, `command_list`, `command_run`, `command_batch`.

| Camada da ficha | No PhotoCraft |
|---|---|
| Documento | `doc_new` com largura, altura e cor de fundo |
| Imagem e logo | `doc_place` com o caminho do arquivo. Depois, transformar para o tamanho e a posição da ficha |
| Forma | Comando de preenchimento ou de forma, achado por `command_list` com filtro |
| Texto | Comando `type.create`, depois `type.edit` para fonte, tamanho e cor |
| Saída | `doc_save` para o arquivo em camadas e `doc_export` para o PNG |

Armadilhas relatadas [S]:

- **A imagem colocada cai no centro**, no tamanho que o programa escolhe. Sempre mova e redimensione depois, e confira com `doc_inspect`.
- **Nunca peça a lista inteira de comandos.** São centenas e a resposta estoura o limite da conversa. Use sempre filtro.
- **Procurar "text" não acha o comando de texto.** Ele se chama `type.create`.
- **Lote não desfaz.** Se um comando do `command_batch` falha, os anteriores ficam. Monte em passos curtos e inspecione entre eles.
- **Salve em passos separados.** Salvar junto com a última edição de texto deu problema no teste.
- **PNG achata as camadas.** Guarde também o arquivo em camadas.

## Conferência obrigatória

Por estar em alfa, toda peça montada no PhotoCraft passa por três checagens antes de ir ao cliente:

1. Renderize a prévia e compare com o PNG de gabarito da rota direta: posição, tamanho e quebra de linha do texto.
2. Abra a logo em 100% e compare com o arquivo original.
3. Se o arquivo vai para alguém com Photoshop, abra o PSD lá uma vez e veja se texto e objeto inteligente chegaram editáveis. O projeto mede ida e volta de PSD em um conjunto de testes, e não garante todo arquivo [P].

Divergiu, a peça sai pela rota direta e o problema entra no registro de rodadas, para a equipe saber.

## Fontes

- README do projeto: https://github.com/storytold/photocraft (lido em 07/12/2026)
- Guia de terceiros com o registro no Claude Code e as armadilhas: https://pasqualepillitteri.it/en/news/23613/craft-suite-mcp-servers-claude-code-guide
