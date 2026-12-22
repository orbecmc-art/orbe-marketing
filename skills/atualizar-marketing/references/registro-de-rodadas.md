# Registro de rodadas

> Verificado em 22/12/2026 · v1.0 · volatilidade: alta (cresce a cada rodada)

Uma entrada por rodada, a mais nova em cima. Formato fixo:

```markdown
## DD/MM/AAAA · vX.Y.Z do plugin
- Escopo: <o que foi conferido>
- Mudou: <fato e arquivo>
- Forma de trabalhar: <regra que mudou, ou "sem mudança">
- Conferido sem mudança: <arquivos>
- Ficou aberto: <o que não deu para conferir>
```

## 22/12/2026 · v1.5.0 do plugin

- Escopo: entrada de cliente. A auditoria saía rasa e em `.md`. A comparação foi feita com uma auditoria antiga da Orbe, em HTML, que o cliente entendia e que convencia.
- Mudou: entrou a skill `auditoria-cliente`, com três referências, exemplo fictício, página com gráficos e script que confere a profundidade antes de montar. Entraram `formatos-de-entrega.md` no método, `engine-modelo.md` na `novo-cliente`, e a página-base e o `arquivo_unico.py` na `design-documentos`. O `inventario_marca.py` passou a ler logo com fundo, PDF e AI, sugere as cores principais e gera a prancha de confirmação.
- Forma de trabalhar: cliente não recebe `.md`. A auditoria de entrada não tem versão resumida. Recorde de visualização só vira referência depois de descontar o anúncio. Cor principal vale depois de confirmada. O objetivo da conta é definido por uma pessoa e fica na engine.
- Conferido sem mudança: trilhas por objetivo, pauta de kickoff, os cinco pilares e as regras de nicho regulado.
- Ficou aberto:
  - Rodar a entrada completa em um cliente novo, da caixa da logo até a engine, e ajustar o que a equipe estranhar.
  - O piso de profundidade (12 publicações, 5 concorrentes, 5 peças de fora) foi escolhido pela Orbe em um teste real. Rever depois de três auditorias.
  - A leitura do Instagram muda quando a plataforma muda. Se o roteiro de coleta quebrar, atualizar `roteiro-da-coleta.md`.

## 07/12/2026 · v1.4.0 do plugin

- Escopo: como fechar post estático sem letra manchada nem logo alterada pelo gerador de imagem, e em que ferramenta. Estudo do PhotoCraft (github.com/storytold/photocraft), do conector e do MCP local da Adobe, do servidor MCP da Figma e do conector do Canva.
- Mudou: entrou a skill `montar-arte`, com a ficha de montagem em camadas, o script que gera PNG, HTML e o script do Photoshop, e três referências de ferramenta (Adobe, PhotoCraft, Canva e Figma). `arte` passa a fechar a arte-base por ela. O método ganhou a linha da skill e a frase de que gerador não escreve nem desenha logo.
- Forma de trabalhar: o gerador de imagem faz só a arte-base. Texto é digitado com a fonte da marca e logo entra do arquivo original, na ferramenta que cada pessoa tem. Peça aprovada vira modelo do cliente, em ficha. Uma assinatura da Adobe atende uma pessoa só.
- Conferido sem mudança: a rota direta foi rodada neste ambiente com fundo, logo e texto de teste. A logo no PNG final bateu com o arquivo original e os avisos de logo ampliada, texto cortado e área segura dispararam.
- Ficou aberto:
  - O script do Photoshop teve só a sintaxe conferida. Falta rodar em um Photoshop da equipe.
  - PhotoCraft, Canva e Figma ainda não foram usados pela Orbe nesta montagem. As instruções do PhotoCraft vêm do README e de um guia de terceiros.
  - Conferir se o plano do Canva da Orbe permite modelo com campos de dados.
  - O MCP local da Adobe está previsto para beta fechado no início de 2027. Reavaliar a rota do Photoshop quando abrir.

## 07/12/2026 · v1.3.0 do plugin

- Escopo: como as skills perguntam e como a entrada de cliente monta o plano. Limites da ferramenta de perguntas conferidos na documentação da Anthropic (1 a 4 perguntas por caixa, 2 a 4 opções, cabeçalho de 12 caracteres, seleção múltipla, campo "Outro").
- Mudou: `perguntas-em-caixa.md` entrou no método com a regra 9 e as caixas fixas de cada skill, e todas as skills passaram a apontar para ele. `novo-cliente` abre sempre com a caixa do que foi contratado e da auditoria, roda a auditoria de entrada quando pedida e monta o plano dos 30 dias em três camadas: fundação comum, módulos dos serviços contratados e trilha do objetivo. `perguntas.md` e `primeiros-passos.md` foram reescritos para isso. `arte`, `brand-kit` e `sem-cara-de-ia` trocaram a pergunta em mensagem pela caixa.
- Forma de trabalhar: paramos de perguntar em texto no chat. Toda pergunta e toda aprovação abrem em caixa de seleção; texto só quando o ambiente não tiver a ferramenta. Quem ativa a entrada de cliente decide na primeira caixa se a auditoria já roda. O plano dos 30 dias só traz o que foi contratado; o resto aparece como "fora do escopo, vale conversar".
- Conferido sem mudança: trilhas por objetivo, pauta de kickoff e pedido de acessos.
- Ficou aberto:
  - Testar as caixas em uma entrada real de cliente e ajustar rótulos e opções que a equipe estranhar.
  - Conferir se o chat dos projetos de cliente no claude.ai já oferece a ferramenta de perguntas; hoje a skill cai para a lista numerada com letras quando não acha a caixa.

## 07/12/2026 · v1.2.0 do plugin

- Escopo: vícios de IA no design. Estudo da skill unslop, de Damir Sokolovsky (github.com/heydamir/unslop, CC BY 4.0), e da skill /arte do plugin "orbe-arte" da Orbe, baixada do ChatGPT.
- Mudou: entraram as skills `sem-cara-de-ia` (adaptação da unslop, com cinco referências, cinco telas de exemplo e os três scripts originais) e `arte` (a /arte da Orbe, com o arquivo de linguagens visuais). `vicios-de-ia.md` entrou no método como porta de entrada das três frentes. `design-documentos`, `criar-conteudo`, `criativos-anuncio`, `cro`, `copy` e `brand-kit` passaram a apontar para elas.
- Forma de trabalhar: nada sai com cara de IA. Texto passa por `escrita-humana.md` e pelo humanizer. Arte de rede social passa pela skill `arte`. Página e tela passam pela skill `sem-cara-de-ia`. Toda peça passa pelo teste do molde e pelo teste do corte.
- Conferido sem mudança: testes do próprio repositório unslop rodados com sucesso neste ambiente (snapshot e vídeo).
- Ficou aberto:
  - Os hooks do plugin "orbe-arte" (lembrete automático de usar a /arte) não vieram. Decidir se entram aqui.
  - Partes da unslop para escrita da direita para a esquerda e para idiomas asiáticos ficaram só no original.
  - Testar `sem-cara-de-ia` em uma página real de cliente e `arte` em uma peça real, e registrar os vícios que escaparem.

## 07/12/2026 · v1.1.0 do plugin

- Escopo: brand kit. Estudo da skill "Brandkit Completo" da Orbe (ChatGPT e Drive), das skills de design system e de marca da mentoria Agência de Valor e dos brandkits prontos da Orbe e da Orbe Ligare. Varredura da pasta "Skills & Plugins" do Drive em busca de outras skills de marketing.
- Mudou: entrou a skill `brand-kit` com cinco referências, modelo de manual e dois scripts. `novo-cliente` entrega o brand kit como terceiro bloco. `instrucoes-modelo.md` ganhou o bloco opcional de marca. `design-documentos` lê os tokens do brandkit e ganhou a fonte Archivo.
- Forma de trabalhar: a marca do cliente fica regrada em `brandkit-<cliente>.md` antes de qualquer peça. Todo par de cores entra com contraste medido.
- Conferido sem mudança: as demais skills de marketing do Drive ("marketingskills-main", "humanizer-main") já estavam na 1.0. "site-architect", "system-architect", "deploy-vps-hostinger", "superpowers-main" e a pasta "Claude Skill's" são de desenvolvimento e não de marketing.
- Ficou aberto:
  - Skill `/arte` do plugin "orbe-arte" no ChatGPT: resolvido na v1.2.0.
  - Nomes e pasta dos arquivos de logo da Orbe em `exemplo-brandkit-orbe.md`.
  - Termos de uso do material da mentoria Agência de Valor (nada foi copiado; ver `LICENCAS-TERCEIROS.md`).
  - Testar a skill `brand-kit` com um cliente real, no modo regras e no kit completo.

## 07/12/2026 · v1.0.0 do plugin

- Escopo: criação do plugin. Pesquisa inicial de Instagram, busca e IA, WhatsApp, TikTok, tendências de 2027 e normas de OAB e CFO.
- Mudou: nada (versão inicial).
- Forma de trabalhar: versão inicial do método.
- Conferido sem mudança: não se aplica.
- Ficou aberto:
  - Conferir na origem (canais do Instagram e do Mosseri) os fatos de Instagram marcados [P, via S] em `estado-do-mercado.md`.
  - Disponibilidade atual do Modo IA do Google em português no Brasil.
  - Itens [NC] de `nichos-regulados.md`: CFBM, Código de Ética Odontológica sobre preço, Decreto 81.871/1978 e Lei 4.591/1964, normas de crédito, RDC 243/2018 da Anvisa.
  - Categoria especial de anúncio da Meta para imóveis e crédito no Brasil.
  - Definições de trabalho dos quatro tipos de conteúdo e a mistura de partida em `framework-orbe.md` são leitura de quem montou o plugin. Validar com a direção da Orbe.
  - Texto de uma linha de cada agente no Modelo 3 de `instrucoes-modelo.md`.
