# Registro de rodadas

> Verificado em 07/12/2026 · v1.0 · volatilidade: alta (cresce a cada rodada)

Uma entrada por rodada, a mais nova em cima. Formato fixo:

```markdown
## DD/MM/AAAA · vX.Y.Z do plugin
- Escopo: <o que foi conferido>
- Mudou: <fato e arquivo>
- Forma de trabalhar: <regra que mudou, ou "sem mudança">
- Conferido sem mudança: <arquivos>
- Ficou aberto: <o que não deu para conferir>
```

## 07/12/2026 · v1.1.0 do plugin

- Escopo: brand kit. Estudo da skill "Brandkit Completo" da Orbe (ChatGPT e Drive), das skills de design system e de marca da mentoria Agência de Valor e dos brandkits prontos da Orbe e da Orbe Ligare. Varredura da pasta "Skills & Plugins" do Drive em busca de outras skills de marketing.
- Mudou: entrou a skill `brand-kit` com cinco referências, modelo de manual e dois scripts. `novo-cliente` entrega o brand kit como terceiro bloco. `instrucoes-modelo.md` ganhou o bloco opcional de marca. `design-documentos` lê os tokens do brandkit e ganhou a fonte Archivo.
- Forma de trabalhar: a marca do cliente fica regrada em `brandkit-<cliente>.md` antes de qualquer peça. Todo par de cores entra com contraste medido.
- Conferido sem mudança: as demais skills de marketing do Drive ("marketingskills-main", "humanizer-main") já estavam na 1.0. "site-architect", "system-architect", "deploy-vps-hostinger", "superpowers-main" e a pasta "Claude Skill's" são de desenvolvimento e não de marketing.
- Ficou aberto:
  - Skill `/arte` do plugin "orbe-arte" no ChatGPT (direção de arte e prompt de imagem): o texto não fica visível na página do plugin. Para trazer, é preciso o arquivo de origem.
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
