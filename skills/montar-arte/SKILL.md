---
name: montar-arte
description: "Monta a arte final em camadas, na ferramenta que cada pessoa tem no computador: direto em HTML com saída em PNG, Photoshop, Illustrator, PhotoCraft, Canva ou Figma. O gerador de imagem faz só o fundo; o texto é digitado com a fonte da marca e a logo entra do arquivo original, sem mancha e sem redesenho. Use quando pedirem para montar ou fechar um post estático, aplicar logo e texto em uma imagem, gerar PSD em camadas, criar modelo de arte do cliente, quando o gerador manchar letra ou alterar logo, quando perguntarem qual ferramenta usar (Photoshop, PhotoCraft, Canva, Figma, Illustrator) ou digitarem /montar-arte."
license: MIT
metadata:
  version: "1.0.0"
---

# Montar arte

Gerador de imagem erra sempre no mesmo lugar: letra manchada, logo redesenhada, preço trocado. A saída é parar de pedir a ele o que ele não sabe fazer. A imagem vira uma camada. Texto, logo, selo e QR code são outras camadas, montadas por cima com arquivo e fonte de verdade.

Esta skill fecha a peça. A direção e o prompt da imagem vêm da skill `arte`. O texto vem de `criar-conteudo`, `copy` ou `criativos-anuncio`. Cor, fonte e logo vêm do `brandkit-<cliente>.md`.

Leia antes: `../metodo-orbe/SKILL.md`, o `brandkit-<cliente>.md` do projeto e, se a peça veio da `arte`, a direção escolhida e a trava de fidelidade do caso.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## A regra das camadas

| Camada | De onde vem | Quem nunca faz |
|---|---|---|
| Fundo, cena, foto tratada | Gerador de imagem (arte-base, sem texto e sem logo) ou foto real do cliente | |
| Película, faixa, forma de apoio | Desenhada na montagem, com a cor do brandkit | |
| Texto: título, apoio, CTA, preço, legal | Digitado na montagem, com o arquivo de fonte da marca | O gerador de imagem |
| Logo, selo, QR code, embalagem com rótulo | Arquivo original (SVG, ou PNG de fundo transparente) | O gerador de imagem |

O pedido ao gerador é sempre de arte-base: sem texto, sem logo, com a zona calma onde o texto vai. Se a imagem já chegou com letra ou logo desenhados pelo gerador, peça outra sem eles ou cubra a área. Não tente consertar letra manchada.

## Passo a passo

### 1. Descubra o que este computador tem

Antes de perguntar, olhe:

- **Ferramentas conectadas na sessão:** Canva, Figma, PhotoCraft, Adobe. Aparecem na lista de ferramentas ou de conectores.
- **Programas instalados**, se houver acesso ao terminal: Chrome ou Chromium, `photocraft-cli`, Photoshop e Illustrator na pasta de aplicativos.
- **Preferência já registrada** da pessoa neste projeto ou na memória.

Depois pergunte, em caixa, só entre o que existe: "Onde você quer fechar esta arte?" A recomendada é a primeira que estiver disponível nesta ordem.

| Ordem | Rota | Quando escolher | Sai o quê | Peso |
|---|---|---|---|---|
| 1 | **Direto, em HTML** | Padrão. Só precisa do Chrome. Igual nos três computadores | PNG final e HTML editável | O mais leve |
| 2 | **Photoshop por script** | A pessoa tem Photoshop e quer o PSD em camadas para ajustar | PSD com texto editável e logo como objeto inteligente | Leve: o script roda dentro do Photoshop, sem o Claude operar a tela |
| 3 | **PhotoCraft** | Quer arquivo em camadas sem assinatura da Adobe | PSD ou arquivo do PhotoCraft, e PNG | Médio. Programa em alfa: confira tudo |
| 4 | **Canva ou Figma** | O cliente ou a equipe edita lá, ou já existe modelo pronto | Design editável na conta | Médio a alto |
| 5 | Operar a tela do programa | Só se nada acima servir | O que a pessoa pedir | O mais pesado e o mais lento |

Peso é quanto de conversa e de tempo a rota gasta. A rota 1 e a rota 2 escrevem um arquivo e pronto. As rotas 3 e 4 são várias chamadas de ferramenta por peça. Operar a tela por captura de imagem custa muitas vezes mais e erra mais: use para um ajuste, nunca para produção.

Guarde a escolha. Na próxima peça da mesma pessoa, siga a mesma rota sem perguntar de novo, a não ser que ela peça outra.

### 2. Escreva a ficha de montagem

A ficha é um JSON que descreve a peça camada por camada: formato, área segura, e para cada camada o arquivo ou o texto, a posição e o tamanho. Uma ficha serve a todas as rotas. O formato completo, os tamanhos por canal e um exemplo estão em `references/ficha-de-montagem.md`.

- Tamanho e área segura do formato vêm de `../brand-kit/references/entregaveis-e-qa.md` e do brandkit.
- Texto exatamente como foi aprovado, com acentos. Suspeita de erro se pergunta, não se corrige sozinho.
- Fonte: o arquivo da marca (`.ttf` ou `.otf`). Sem o arquivo, peça. Fonte parecida não serve.
- Logo: o arquivo original. Só a largura é definida; a altura segue a proporção. Respeite a área de proteção e a largura mínima do brandkit.
- Contraste do texto sobre a imagem: use só os pares que o brandkit lista como legíveis. Se a imagem atrapalha, entra película ou faixa, e não contorno nem sombra pesada.

### 3. Monte

**Rota 1, direto.** Um comando gera o PNG no tamanho exato, o HTML editável e a conferência mecânica:

```bash
python3 <skill>/scripts/montar_arte.py ficha.json
python3 <skill>/scripts/montar_arte.py ficha.json --escala 2 --saida ./entrega
```

Sem terminal no ambiente, monte a mesma ficha como peça em HTML pela skill `design-documentos`, que parte de `../design-documentos/assets/carrossel-base.html`.

**Rota 2, Photoshop.** Acrescente `--jsx`. Sai um script que a pessoa roda em Arquivo > Scripts > Procurar. Ele cria o documento, coloca imagem e logo como objeto inteligente a partir do arquivo original, cria as camadas de texto com a fonte e salva o PSD ao lado. Detalhes, Illustrator e o que existe de conexão direta com a Adobe em `references/adobe.md`.

**Rota 3, PhotoCraft.** Pelo servidor MCP ou pela linha de comando do `photocraft-cli`, seguindo a mesma ficha. Instalação, ferramentas e armadilhas em `references/photocraft.md`.

**Rota 4, Canva ou Figma.** Pelo conector da sessão: sobe a imagem e a logo como arquivo, cria o design no tamanho da ficha e aplica o texto. Em `references/canva-e-figma.md`.

Em qualquer rota, rode antes a rota 1 quando houver terminal. Ela leva segundos, mostra a peça pronta para aprovar e serve de gabarito para conferir o que sair da outra ferramenta.

### 4. Confira

Olhe a peça em 100%. Revisão sem ver a imagem não conta.

- [ ] A logo é o arquivo original, sem recorte, distorção, recolorido nem ampliação além do tamanho do arquivo
- [ ] Todo texto está na fonte da marca, com acento e pontuação certos, sem corte e sem linha órfã
- [ ] Texto e logo dentro da área segura do formato
- [ ] Contraste do texto dentro dos pares do brandkit
- [ ] O tamanho do arquivo é o do formato pedido
- [ ] Nenhum texto, número, selo ou logo foi desenhado pelo gerador de imagem
- [ ] Passou pela lista de peça e imagem de `../metodo-orbe/references/vicios-de-ia.md`

O script avisa logo ampliada, texto cortado, fonte que não carregou e camada fora da área segura. Aviso se resolve, não se ignora.

### 5. Entregue e guarde o modelo

Entregue o PNG, o arquivo editável da rota escolhida e a ficha. Diga o que conferiu e o que ficou para a pessoa conferir no programa dela.

Peça aprovada vira modelo do cliente: salve a ficha como `modelos/<cliente>/<formato>-<tipo>.json`, junto da logo e das fontes. A próxima peça do mesmo tipo troca só a imagem e o texto. É assim que a equipe inteira produz igual, cada uma na sua ferramenta.

## Regras

- **O gerador de imagem nunca escreve e nunca desenha logo.** Vale mesmo quando ele "quase acertou".
- **A ferramenta é da pessoa, o padrão é da ficha.** Quem tem Photoshop usa Photoshop, quem não tem usa a rota direta. A peça sai igual.
- **Uma licença, uma pessoa.** Não oriente ninguém a usar a conta Adobe, Canva ou Figma de outra pessoa. A regra de cada uma está nas referências.
- **Nada de instalar programa sem o sim de quem usa o computador.** Instalação e conexão de conta abrem em caixa.
- **Não invente o que falta.** Sem logo em arquivo, sem fonte ou sem texto aprovado, a peça para e o que falta vira `[FALTA: ...]`.
- **Nicho regulado** segue `../metodo-orbe/references/nichos-regulados.md` antes de fechar o texto.

## Referências

| Arquivo | Quando ler |
|---|---|
| `references/ficha-de-montagem.md` | Sempre, para escrever a ficha |
| `references/adobe.md` | Photoshop, Illustrator, conector da Adobe, licença |
| `references/photocraft.md` | PhotoCraft: instalar, conectar, montar, limites |
| `references/canva-e-figma.md` | Canva e Figma pelo conector |
| `scripts/montar_arte.py` | Ficha para PNG, HTML e script do Photoshop |
