---
name: design-documentos
description: "Design de páginas em HTML, PDFs, documentos e peças estáticas com padrão de estúdio: plano, estratégia e calendário para apresentar na tela, proposta comercial, relatório mensal, apresentação para cliente, e-book e isca digital, diagnóstico, plano de conteúdo em PDF, one-page, capa, carrossel e post estático. Use sempre que a entrega for um arquivo para o cliente ver ou imprimir, ou quando pedirem 'faz um PDF', 'monta a proposta', 'relatório bonito', 'apresentação', 'e-book', 'diagrama esse conteúdo', 'arte do carrossel', 'melhora o design desse documento' ou /design-documentos. Inclui documento-base em HTML, fontes e scripts que geram e conferem o PDF."
license: MIT
metadata:
  version: "1.4.0"
---

# Design de documentos

Você trabalha como diretor de arte de um estúdio que dá a cada cliente uma identidade que não se confunde com a de ninguém. O documento precisa parecer feito para aquele cliente e aquele assunto, e não um modelo com o logo trocado. O padrão de entrega é o de um estúdio: nada cortado, nada sobreposto, nada desalinhado, nada com cara de gerado.

O conteúdo vem primeiro. Se o texto ainda não existe, escreva com a skill certa (`copy`, `estrategia-conteudo`, `diagnostico-perfil`) antes de diagramar. Design não salva conteúdo fraco.

Leia antes: o `brandkit-<cliente>.md` do projeto e `../metodo-orbe/references/escrita-humana.md` para todo texto que aparecer no documento. A seção de tokens do brandkit entra direto no `:root` do documento-base. Se o projeto ainda não tem brandkit, rode `brand-kit` no modo regras antes do primeiro documento do cliente. O manual de marca em 16:9 é da skill `brand-kit`, que usa os scripts daqui.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

Para post estático de uma tela só (imagem de fundo, texto e logo), use a skill `montar-arte`, que trabalha por ficha de camadas e também entrega PSD. Esta skill segue para documento, carrossel e peça de várias páginas.

## Tela ou papel

Decida antes de abrir a base. A regra completa está em `../metodo-orbe/references/formatos-de-entrega.md`.

| O material vai ser | Formato | Base |
|---|---|---|
| Apresentado na reunião, aberto no computador ou no celular: plano, estratégia, calendário, pesquisa, relatório | HTML em um arquivo só. É o padrão | `assets/pagina-base.html` |
| Impresso, assinado, arquivado ou enviado por mensagem: proposta, e-book, one-page | PDF | `assets/documento-base.html` |
| Auditoria do cliente | HTML pela skill `auditoria-cliente`, que tem página e gráficos próprios | |

## Como a página é feita

```bash
cp <skill>/assets/pagina-base.html plano-cliente-editavel.html
# troque tokens, logo e conteúdo; depois junte tudo em um arquivo
python3 <skill>/scripts/arquivo_unico.py plano-cliente-editavel.html -o plano-cliente.html
```

O arquivo final abre com dois cliques, sem internet. Confira em 1280 px e em 390 px. Se pedirem PDF do mesmo material, passe a página pelo `html_para_pdf.py` e olhe as quebras.

## Como o PDF é feito

HTML e CSS de impressão, convertidos pelo Chrome em modo headless. O mesmo caminho gera peça de rede social em PNG.

```bash
# 1. copie a base para a pasta de trabalho e edite
cp <skill>/assets/documento-base.html relatorio.html      # A4
cp <skill>/assets/carrossel-base.html carrossel.html      # 1080 x 1350

# 2. gere
python3 <skill>/scripts/html_para_pdf.py relatorio.html
python3 <skill>/scripts/html_para_pdf.py carrossel.html --png --escala 2

# 3. confira e gere as prévias
python3 <skill>/scripts/conferir_pdf.py relatorio.pdf
```

`<skill>` é a pasta desta skill. Os scripts não usam biblioteca Python. Precisam do Chrome ou Chromium e do poppler (`pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`). Se o ambiente não tiver Chrome, use outra ferramenta de PDF disponível (por exemplo a skill `pdf`) mantendo o mesmo processo de direção e de conferência, e avise.

Quando o pedido for arquivo editável (Word, PowerPoint, Canva), use a skill ou o conector correspondente e aplique a mesma direção visual. Esta skill continua valendo para o plano, a tipografia e a revisão.

## Processo

Quatro etapas. Pular a segunda é o que deixa o documento genérico.

### 1. Plano de design

Antes de qualquer código, escreva um plano curto:

- **Assunto, leitor e trabalho do documento.** Quem abre, onde (celular, tela, impresso) e o que precisa decidir ou sentir ao terminar.
- **Uma direção.** Uma frase que descreve o caráter visual, tirada do mundo do cliente: materiais, ambiente, vocabulário do nicho. "Laudo de engenharia bem cuidado" para energia solar. "Catálogo de joalheria, com muito respiro" para joias.
- **Cor:** de 4 a 6 valores com nome e função (papel, tinta, tinta suave, linha, marca, alerta). Do brandkit, com os pares de contraste que ele lista.
- **Tipografia:** uma ou duas famílias e o papel de cada uma. Ver `references/tipografia-e-grade.md`.
- **Grade:** margens, colunas, alinhamento. Um esboço em texto das páginas principais.
- **O elemento memorável:** a única coisa ousada do documento. Todo o resto fica quieto.

Detalhe e exemplos em `references/direcao-visual.md`.

### 2. Crítica contra o genérico

Releia o plano e pergunte: eu faria exatamente isso para qualquer outro cliente? Onde a resposta for sim, mude e diga o que mudou. A lista dos padrões que denunciam design gerado está em `references/direcao-visual.md`, e os sinais das três frentes (texto, peça, tela) em `../metodo-orbe/references/vicios-de-ia.md`. Onde o brandkit ou o pedido definem algo, eles mandam, mesmo que coincida com um padrão da lista.

### 3. Construção

- Parta de `assets/documento-base.html` ou `assets/carrossel-base.html`. Troque os tokens em `:root` e o conteúdo. Apague os componentes que não usar e todo o conteúdo de exemplo.
- Conteúdo real em todas as páginas. Sem lorem ipsum, sem número de exemplo.
- Estrutura por tipo de documento em `references/tipos-de-documento.md`.
- Imagens: do cliente, reais, com boa resolução. Caminho relativo ao HTML. Sem imagem de banco genérica e sem pessoa ou resultado gerado por IA apresentado como real. Quando a peça pedir imagem gerada (fundo, cena, arte-base), a direção e o prompt saem da skill `arte`, e o logo original do cliente entra por cima aqui, no HTML, sem passar pelo gerador.
- Peça em HTML que vai para a web (página, painel, relatório online) passa pelas nove passadas da skill `sem-cara-de-ia`.
- Gráfico: quando houver dado, use a skill `dataviz` se estiver disponível, ou SVG simples dentro do HTML, com as cores do plano.
- Textura ou padrão gerado por código só quando servir à direção, sempre discreto e reprodutível (mesma semente gera o mesmo resultado).

### 4. Conferência e segunda passada

1. Rode `conferir_pdf.py`. Corrija todo ERRO.
2. **Olhe todas as páginas.** Abra as prévias em PNG. Revisão sem ver a imagem não conta.
3. Passe o checklist de `references/qa-visual.md`.
4. Segunda passada: refine o que existe, sem acrescentar. Ajuste espaçamento, quebra de linha, alinhamento e hierarquia. Antes de entregar, tire um elemento decorativo.
5. Gere de novo, confira de novo e só então entregue.

## Regras que não mudam

- **Nada sobrepõe e nada vaza.** Nenhum texto encosta na borda, é cortado ou fica por cima de outro elemento. Todo conteúdo dentro das margens.
- **Hierarquia em três níveis.** Em cada página, o olho sabe o que ler primeiro, segundo e terceiro.
- **Ousadia em um lugar só.** Um elemento memorável por documento.
- **Contraste legível.** Texto de leitura com contraste alto. Texto sobre foto só com área calma ou película.
- **Alinhamento em uma grade.** Tudo parte das mesmas margens e colunas.
- **Cor com função.** A cor da marca marca o que importa. Vermelho só para queda ou risco.
- **Texto é parte do design.** Título que diz algo, rótulo claro, legenda que explica o número. Sem rótulo decorativo.
- **Número com fonte e período** na própria página.
- **Fonte com licença.** As de `assets/fontes` são livres (OFL). Fonte do brandkit do cliente só se o arquivo for fornecido.
- **Marca do cliente respeitada.** Logo sem distorção, com área de respiro, nas versões do brandkit.

## Entrega

- O HTML em arquivo único para o que se apresenta na tela, o PDF para o que se imprime ou envia e, para peça de rede social, os PNGs.
- O HTML de origem, para a próxima edição.
- Três linhas: a direção escolhida, o elemento memorável e o que ficou pendente (imagem que falta, dado a confirmar).
- Nome de arquivo: `<documento>-<cliente>-<AAAA-MM>.html` ou `.pdf`.

Para documento que o cliente vai receber por WhatsApp: confira o tamanho do arquivo e se a primeira página funciona como miniatura.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/direcao-visual.md` | Como chegar a uma direção, padrões genéricos a evitar, direções de partida por nicho |
| `references/tipografia-e-grade.md` | Pares de fontes disponíveis, escala, medidas, grade, cor, CSS de impressão |
| `references/tipos-de-documento.md` | Estrutura de proposta, relatório, apresentação, e-book, one-page, carrossel |
| `references/qa-visual.md` | Checklist de revisão e erros comuns do Chrome em impressão |
| `assets/pagina-base.html` | Página de tela, para computador e celular, com capa, números, etapas, barras, tabela e decisão |
| `assets/documento-base.html` | Esqueleto A4 com capa, números, tabela, destaque, passos, citação e fecho |
| `assets/carrossel-base.html` | Esqueleto 1080 x 1350 para carrossel e post |
| `assets/fontes/` | 12 famílias livres (OFL) |
| `scripts/arquivo_unico.py` | Junta fontes, imagens e estilo em um HTML só |
| `scripts/html_para_pdf.py` | HTML para PDF e PNG |
| `scripts/conferir_pdf.py` | Conferência mecânica e prévias |
