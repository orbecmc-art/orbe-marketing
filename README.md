# Orbe Marketing · Plugin (v1.5.0)

O jeito de a Orbe fazer marketing, em um plugin só. Dezessete skills que seguem o mesmo método (Framework Orbe), leem a mesma engine, o mesmo briefing e o mesmo brandkit do cliente e entregam no mesmo padrão. Cada skill serve a um momento do trabalho.

| Skill | Quando usar | Comando |
|---|---|---|
| `metodo-orbe` | Base de tudo. Decide por onde começar e qual skill resolve. Guarda o Framework Orbe, as regras de escrita, o estado do mercado e os nichos regulados | `/metodo-orbe` |
| `novo-cliente` | Cliente entrou. Abre com a caixa do que foi contratado e da auditoria (agora, só a vitrine ou na semana 1) e devolve as instruções do projeto no padrão da Orbe, o briefing, o brand kit com as cores confirmadas, a auditoria em HTML, a engine com o objetivo e os primeiros 30 dias, montados pelos serviços contratados | `/novo-cliente` |
| `auditoria-cliente` | A primeira entrega que o cliente vê. Conta, vitrine ponto a ponto com perfil de hoje e ideal, melhores posts, mercado, concorrentes, o que funciona fora, anúncios, voz do cliente e plano de 90 dias. Sai em HTML com a marca dele, com gráficos. Tem piso de profundidade: abaixo dele, não monta | `/auditoria-cliente` |
| `brand-kit` | Regrar a marca do cliente: pede a logo, extrai as cores, mostra a prancha para confirmar e registra contraste, tipografia, logo, tom de voz e escrita. Modo regras (um arquivo para o projeto) e kit completo (manual em PDF, modelos, SVG e PNG), com análise de logo e decisão sobre refinamento ou rebranding | `/brand-kit` |
| `diagnostico-perfil` | Revisão rápida da vitrine, ou conferência depois das correções: Instagram, link, Perfil da Empresa no Google. Registra a linha de base | `/diagnostico-perfil` |
| `estrategia-conteudo` | Pilares, mistura dos quatro tipos, matriz de ideias, calendário, lista de gravação, blog em pilar e cluster | `/estrategia-conteudo` |
| `criar-conteudo` | Roteiro de Reels, carrossel, stories, legenda, série. Sempre nos sete blocos | `/criar-conteudo` |
| `copy` | Página, landing page, proposta, e-mail, roteiro de WhatsApp, revisão de texto | `/copy` |
| `criativos-anuncio` | Ângulos, conceitos, ganchos, textos e plano de teste de anúncio | `/criativos-anuncio` |
| `seo` | SEO local, busca por IA, auditoria técnica, páginas de serviço | `/seo` |
| `cro` | Página, formulário ou funil que não converte | `/cro` |
| `inteligencia-mercado` | Concorrentes, benchmark de anúncios, voz do cliente, demanda de busca de um cliente | `/inteligencia-mercado` |
| `design-documentos` | Página em HTML para apresentar (plano, estratégia, relatório), PDF, proposta, e-book, carrossel. Com bases em HTML, fontes e scripts | `/design-documentos` |
| `arte` | Arte de rede social com acabamento de estúdio: brainstorm, três direções, prompt final de imagem, trava de fidelidade de logo, pessoa e produto, e conferência. É a /arte do plugin orbe-arte | `/arte` |
| `montar-arte` | Fechar a arte final em camadas: imagem de fundo, texto digitado com a fonte da marca e logo do arquivo original. Escolhe a ferramenta de cada computador (direto em PNG, Photoshop por script, PhotoCraft, Canva ou Figma) e guarda o modelo do cliente em ficha | `/montar-arte` |
| `sem-cara-de-ia` | Página, site, loja, painel ou peça em HTML com cara de IA: auditoria dos vícios, direção em cinco linhas e nove passadas de correção. Adaptação da unslop, de Damir Sokolovsky | `/sem-cara-de-ia` |
| `atualizar-marketing` | Pesquisa de mercado e autoatualização do plugin, com diff para aprovação | `/atualizar-marketing` |

Trabalha junto com os outros plugins da casa: `meta-ads-orbe` (plataforma, dados e execução de Meta Ads) e `orbe-video` (edição e motion). Este plugin cuida da estratégia, da mensagem e do documento.

## Como o trabalho flui

```
novo-cliente (material → brand-kit com cores confirmadas → auditoria-cliente em HTML → engine com o objetivo → plano) → estrategia-conteudo
      → criar-conteudo · copy · criativos-anuncio · seo · cro
      → arte (direção e imagem) → montar-arte (texto e logo em camadas, na ferramenta de cada pessoa) · design-documentos (relatório, proposta, apresentação) · sem-cara-de-ia (página e tela)
atualizar-marketing mantém tudo em dia, todo mês
```

Todas as skills leem três arquivos do projeto, que saem da `novo-cliente`: a `engine-<cliente>.md` (objetivo, estratégia, achados e decisões), o `briefing-<cliente>.md` (fatos do negócio) e o `brandkit-<cliente>.md` (a marca).

**O arquivo certo para quem vai abrir.** É a regra 10 do método. O que o cliente vê sai em HTML com a marca dele, e em PDF quando for pedido, impresso ou assinado. O `.md` fica para os arquivos que as skills leem. Tabela em `skills/metodo-orbe/references/formatos-de-entrega.md`.

**Pergunta abre em caixa.** É a regra 9 do método. Nenhuma skill pergunta em texto solto no chat: toda pergunta e toda aprovação abrem em caixa de seleção, com opções para clicar e o campo "Outro" para resposta livre. As caixas de cada skill estão em `skills/metodo-orbe/references/perguntas-em-caixa.md`. Lista numerada no chat só quando o ambiente não tiver a ferramenta de perguntas.

**Nada sai com cara de IA.** É a regra 6 do método. A porta de entrada é `skills/metodo-orbe/references/vicios-de-ia.md`, com os sinais de três frentes: texto (escrita humana e humanizer), peça e imagem (`arte`) e tela e página (`sem-cara-de-ia`).

## Instalação

O passo a passo para mandar à equipe, com os três caminhos (link no app Claude, Claude Code e zip), está em `docs/instalacao-equipe.md`. O resumo:

**Pelo repositório (recomendado).** O repositório é público e é também um marketplace (`.claude-plugin/marketplace.json`, nome `orbe`). Ninguém precisa de conta no GitHub para instalar.

- App Claude (Cowork) e claude.ai: Customize > Plugins > Add marketplace, com `orbecmc-art/orbe-marketing`, e depois Install. Ligue Sync automatically no marketplace para receber as versões novas.
- Claude Code: `/plugin marketplace add orbecmc-art/orbe-marketing` e depois `/plugin install orbe-marketing@orbe`. Para atualizar: `/plugin marketplace update orbe`. A atualização automática se liga em `/plugin`, em Marketplaces. Em computador sem chave SSH do GitHub, use `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.
- A sincronização pela organização (Organization settings > Plugins & skills > Sync from GitHub) só aceita repositório privado ou interno. Com o repositório público, ela não está disponível.

**Pelo zip.** `bash scripts/empacotar.sh` gera `dist/orbe-marketing-vX.Y.Z.zip`. No Claude Desktop ou no Cowork, envie o zip em Customize > Plugins. O plugin fica na conta da pessoa e vale também no chat e no Claude Code; não instale pelo zip e pelo repositório na mesma conta, para não duplicar. Para instalar uma skill só, envie a pasta dela em Customize > Skills. As skills dependem de `metodo-orbe`; instale as duas juntas.

**Requisitos da skill sem-cara-de-ia:** para copiar uma página do ar e para o vídeo de antes e depois, Node com Playwright (`npm install -D playwright` e `npx playwright install chromium`); o vídeo pede também o ffmpeg. A auditoria, a direção e as nove passadas não dependem disso.

**Requisitos da skill montar-arte:** Google Chrome ou Chromium para gerar o PNG; Pillow é opcional. Photoshop, PhotoCraft, Canva e Figma só são precisos para quem escolher essas rotas.

**Requisitos das skills de design e de brand kit:** Google Chrome ou Chromium e poppler (`brew install poppler` no Mac) para gerar PDF e PNG. O inventário de logos usa o Pillow (`pip3 install Pillow`) para medir PNG e JPG, e o poppler para logo em PDF; SVG é lido sem nenhum dos dois. Sem essas ferramentas, as skills ainda fazem a direção, o arquivo de regras e o HTML, e avisam o que não foi gerado.

## Estrutura

```
.claude-plugin/        plugin.json e marketplace.json
skills/<skill>/        SKILL.md, references/, e em auditoria-cliente, design-documentos, brand-kit, sem-cara-de-ia e montar-arte também assets/ ou scripts/
scripts/validar.py     confere frontmatter, cabeçalhos, caminhos citados e referências órfãs
scripts/empacotar.sh   valida e gera o zip em dist/
LICENCAS-TERCEIROS.md  de onde veio cada método e as licenças
licencas/              texto integral da Apache 2.0 (a CC BY 4.0 da unslop fica na pasta da skill sem-cara-de-ia)
```

Convenções:

- Toda referência começa com `> Verificado em DD/MM/AAAA · vX.Y · volatilidade: baixa|média|alta` e termina com atribuição ou changelog quando couber.
- Fato de mercado leva marca de origem: [P] primária, [S] secundária, [C] leitura da casa, [NC] não conferido.
- O que falta de informação vira `[FALTA: ...]`. O que foi assumido vira `[SUPOSIÇÃO: ...]`. Nada é inventado.
- Texto para cliente ou público segue `metodo-orbe/references/escrita-humana.md` e passa pela skill `humanizer`.
- Peça visual passa pela frente dela em `metodo-orbe/references/vicios-de-ia.md`, pelo teste do molde e pelo teste do corte.
- Todo SKILL.md aponta para `metodo-orbe/references/perguntas-em-caixa.md`. O validador reprova a skill que não apontar.

## Manutenção

Pedir "atualiza o plugin de marketing" ou `/atualizar-marketing` aciona a rotina. Ela pesquisa as fontes, compara com o que está escrito, propõe o diff e só aplica o que for aprovado. Cadência sugerida: mensal para o que venceu, trimestral para nichos regulados e SEO.

Fluxo no repositório: cada rodada aprovada vira um commit, com a versão nova em `.claude-plugin/plugin.json` e uma tag `vX.Y.Z`. Sem trocar a versão, o Claude Code não entrega a atualização. Se uma rodada trouxer erro, `git revert` desfaz só ela.

Antes de publicar: `python3 scripts/validar.py`.

## O que ainda depende da Orbe

Pontos que a versão 1.0 assumiu e que a direção precisa confirmar. Estão listados também em `skills/atualizar-marketing/references/registro-de-rodadas.md`.

1. As definições de trabalho dos quatro tipos de conteúdo e a mistura de partida, em `skills/metodo-orbe/references/framework-orbe.md`.
2. O texto de uma linha de cada agente no molde interno (Modelo 3), em `skills/novo-cliente/references/instrucoes-modelo.md`.
3. Os itens de nicho regulado marcados [NC], em `skills/metodo-orbe/references/nichos-regulados.md`.
4. O formulário de briefing: o modelo em `skills/metodo-orbe/references/briefing-modelo.md` foi criado do zero. Se a Orbe já tem um, ele substitui.
5. O brandkit da própria Orbe entrou na 1.1 como `skills/brand-kit/references/exemplo-brandkit-orbe.md`, tirado do manual de 28 páginas. Falta listar os arquivos de logo (nomes e pasta) e confirmar o que a marca não tem.
6. Os termos de uso do material da mentoria Agência de Valor, citado em `LICENCAS-TERCEIROS.md`. Nenhum texto ou código de lá foi copiado; se a Orbe preferir, a menção sai.

7. Os hooks do plugin orbe-arte, que lembram de usar a /arte em todo pedido de arte, não vieram na 1.2. Se a Orbe quiser o lembrete automático dentro deste plugin, eles entram na próxima versão.
8. As skills `arte` e `sem-cara-de-ia` ainda não rodaram em peça e página reais de cliente. Os vícios que escaparem na primeira revisão entram em `vicios-de-ia.md`.

9. As caixas de pergunta da 1.3 ainda não rodaram em uma entrada real de cliente. Rótulo ou opção que a equipe estranhar se ajusta em `skills/metodo-orbe/references/perguntas-em-caixa.md`.
10. A skill `montar-arte` foi testada só na rota direta (PNG). O script do Photoshop precisa rodar uma vez na máquina de quem usa Photoshop, e PhotoCraft, Canva e Figma ainda não foram usados pela equipe nessa montagem.
11. A `auditoria-cliente` rodou em um perfil real antes de sair. A leitura do Instagram depende do navegador da pessoa ou de prints, e o desconto de verba depende do acesso à conta de anúncios.

Verificado em 22/12/2026. Documento vivo.

## Changelog

- **1.5.0 (22/12/2026):** entrada de cliente mais profunda. Skill `auditoria-cliente`: vitrine ponto a ponto com o perfil de hoje ao lado do ideal (nome, foto, bio, destaques com capa, fixados), melhores posts pela mediana e sem a verba, mercado, concorrentes com o que dá e o que não dá certo, peças de fora adaptadas, em uma página HTML com a marca do cliente e gráficos, e com piso de profundidade conferido por script. `engine-<cliente>.md`, com o objetivo definido pelo responsável da conta. Regra 10 do método e `formatos-de-entrega.md`: visual em HTML, PDF quando pedido, `.md` só para arquivo de trabalho. `brand-kit` ganha a "Entrada da marca": pede a logo, extrai as cores (também de JPG com fundo, PDF e AI), gera prancha e confirma em caixa. `design-documentos` ganha a página-base para tela e o script de arquivo único. Dezessete skills, 48 referências.
- **1.4.0 (07/12/2026):** skill `montar-arte`, para fechar post estático sem letra manchada nem logo alterada: o gerador faz só a arte-base, o texto é digitado com a fonte da marca e a logo entra do arquivo original. Ficha de montagem em camadas, script que gera PNG, HTML editável e script do Photoshop, e guias de Adobe, PhotoCraft, Canva e Figma. Dezesseis skills, 43 referências.
- **1.3.0 (07/12/2026):** perguntas em caixa de seleção em todas as skills (regra 9 do método e `perguntas-em-caixa.md`, com as caixas fixas de cada skill; o validador cobra o apontamento). `novo-cliente` abre sempre com a caixa do que foi contratado e da auditoria, roda a auditoria de entrada quando pedida e monta o plano dos 30 dias em três camadas: fundação comum, módulos por serviço contratado e trilha do objetivo. Quinze skills, 39 referências.
- **1.2.0 (07/12/2026):** frente contra os vícios de IA no design. Skill `sem-cara-de-ia`, adaptação em português da unslop, de Damir Sokolovsky (CC BY 4.0), com sinais, valores, visuais, exemplos, vídeo de antes e depois e os scripts originais. Skill `arte`, a /arte do plugin orbe-arte da Orbe, com as linguagens visuais validadas. `vicios-de-ia.md` no método, com os sinais de texto, peça e tela, o teste do molde e o teste do corte. Regra 6 do método passa a ser "nada com cara de IA". Design, conteúdo, anúncio, página, copy e brand kit apontam para as skills novas. Quinze skills, 38 referências.
- **1.1.0 (07/12/2026):** skill `brand-kit`, trazida da skill "Brandkit Completo" da Orbe, com modo regras da marca (`brandkit-<cliente>.md`), referência de voz e escrita, roteiro do manual página a página, modelo de manual em 16:9, inventário de logos com cores e contraste e verificador de SVG. `novo-cliente` passa a entregar cinco blocos, com o brand kit, e as instruções do projeto ganham o bloco de marca. `design-documentos` lê os tokens do brandkit. Entrou a fonte Archivo e o brandkit da própria Orbe como exemplo. Treze skills, 31 referências.
- **1.0.0 (07/12/2026):** versão inicial. Doze skills, 26 referências, documento-base e carrossel-base em HTML, 11 famílias de fontes livres, scripts de PDF, validação e empacotamento.
