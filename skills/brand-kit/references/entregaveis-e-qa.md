# Entregáveis, vetores e controle de qualidade

> Verificado em 07/12/2026 · v1.0 · volatilidade: baixa (os tamanhos de peça são padrão de produção da casa, não especificação de plataforma)

Este contrato vale para um kit completo. Em revisão pontual, mantenha o escopo pedido e atualize apenas os arquivos afetados, sem regenerar ou redesenhar o restante.

## Organização sugerida

```text
Marca-Brandkit/
  00-Regras/             brandkit-<cliente>.md, o arquivo que sobe no projeto
  01-Manual/             manual editável (HTML ou PPTX) e PDF de leitura
  02-Logos/SVG/          variantes oficiais em curvas
  02-Logos/PDF-vetorial/ mesmas artes, sem rasterizar
  02-Logos/PNG/          transparência e variações de uso
  03-Elementos/SVG/      padrões, elementos e componentes da identidade
  03-Elementos/PNG/      versões prontas para colar
  04-Modelos/SVG/        peças com objetos editáveis
  04-Modelos/PNG/        exportações finais
  05-Brandkit-paginas/   uma prancha por página do manual
  06-Mockups/            aplicações fotográficas e respectivas limitações
  07-Fontes-e-licencas/  somente arquivos redistribuíveis e instruções
  08-Diagnostico-e-referencias/ análise, links de cases e decisões aprovadas
  LEIA-ME.md
  INVENTARIO.csv
```

Adapte os nomes ao projeto. Use arquivos legíveis, como `marca-logo-horizontal-principal-transparente-2048w.png`. Não crie variantes sem suporte na identidade. O ZIP contém a mesma versão final entregue separadamente.

## O que conta como vetor

- Logo ou elemento vetorial: caminhos, formas, preenchimentos e curvas reais, escaláveis. Nenhum bitmap escondido em `<image>`, filtro, imagem de fundo ou `<foreignObject>`.
- Prefira os originais SVG, PDF vetorial, EPS ou AI disponíveis. Preserve geometria, proporções e curvas. Não redigite o nome usando uma fonte parecida para imitar o logotipo.
- Uma fonte raster pode ser reconstruída tecnicamente apenas se a fidelidade puder ser verificada. Compare sobreposição, silhueta, espaços internos e proporções. Identifique reconstruções não aprovadas. Se o raster estiver ilegível, peça o mestre vetorial; não invente curvas para aparentar conclusão.
- SVG de peça com fotografia é **misto**. Mantenha a foto raster incorporada e os textos, logos e componentes como objetos próprios. Use imagens incorporadas, sem links para a máquina original.
- SVG de texto editável pode depender de fonte instalada. Inclua nome, peso e instalação no guia. Para logos finais, preserve a versão original e entregue uma cópia em curvas. Para modelos com texto, entregue versão editável e, quando viável, uma cópia em curvas para aparência estável, sem substituir a editável.
- SVG tem uma prancha principal. Para o manual completo, exporte arquivos numerados por página; não prometa um SVG multipágina equivalente ao manual. Guarde `viewBox`, proporção, grupos identificáveis e dimensões coerentes.
- PDF preserva vetor quando a origem e a exportação o permitem. O manual com fotos é misto. Separe os PDFs vetoriais dos logos e elementos do PDF de leitura.
- AI ou EPS só quando solicitados e suportados por exportador real. Nunca apenas mude a extensão.

## Tamanhos e transparência

Os tamanhos abaixo são padrões de produção desta skill, não afirmações de especificações atuais de plataformas. Respeite formatos pedidos e verifique requisitos oficiais se prometer conformidade com uma plataforma. O estado atual das plataformas está em `../../metodo-orbe/references/estado-do-mercado.md`.

| Ativo | Entrega sugerida |
| --- | --- |
| Logo horizontal | PNG com larguras de 512, 1024 e 2048 px, altura proporcional |
| Símbolo ou avatar oficial | PNG 512×512 e 1024×1024, área segura e sem inventar símbolo |
| Post retrato | SVG editável e PNG 1080×1350 |
| Post quadrado, quando útil | SVG editável e PNG 1080×1080 |
| Story ou quadro vertical | SVG editável e PNG 1080×1920 |
| Carrossel | Arquivos por quadro, mesmas dimensões e sequência numerada |
| Elementos gráficos | SVG e PNG na resolução de uso e, se útil, 2× |

Logos transparentes usam canal alfa verdadeiro, sem fundo xadrez desenhado ou halo. Exporte PNG em sRGB, sem esticar ou ampliar artificialmente fotografia de baixa resolução. Mantenha uma versão do logo com área de proteção e explique a diferença para eventual arquivo com limites justos.

Peças prontas preservam o fundo intencional. Não use transparência por padrão em posts. A versão branca precisa de fundo escuro na prévia, mas o PNG branco transparente continua sem fundo.

## Modelos para o cotidiano

Selecione aplicações relevantes ao negócio. Sem recorte mais específico, uma base útil inclui três posts com imagem, uma sequência curta de carrossel e um quadro vertical com faixa de identificação e legenda, além de uma aplicação comercial e uma aplicação física quando fizer sentido.

Entregue os arquivos individuais, não apenas imagens de peças dentro de mockups. Use textos específicos e editáveis, com exemplos compatíveis com o tom de voz. Não invente endereços, contatos, resultados ou clientes. Campos desconhecidos de modelos precisam ser identificados como substituíveis, não apresentados como dados reais.

Para peça física ou impressa, informe dimensões reais e sangria e perfil quando definidos. Um mockup de cartão ou parede não é arquivo de produção para gráfica. Não rotule como pronto para impressão sem esses requisitos.

Os modelos de post e carrossel podem partir de `../../design-documentos/assets/carrossel-base.html`, com os tokens do brandkit.

## Inventário e guia

`INVENTARIO.csv` deve registrar pelo menos arquivo, categoria, formato, tamanho ou viewBox, transparência, natureza (`vetor`, `raster` ou `misto`), fonte, status (`oficial`, `derivado`, `proposta` ou `reconstrução`) e observações de licença e fonte. O script `scripts/inventario_marca.py --csv` gera a tabela com as colunas medidas; categoria, fonte e status são preenchidos à mão.

`LEIA-ME.md` deve explicar qual arquivo usar em apresentações, redes sociais, edição vetorial e impressão, quais fontes instalar, como editar textos, o que foi proposto e o que permanece pendente. Fotos conceituais e mockups não podem parecer registros reais da empresa.

## Verificação estrutural

O verificador é somente leitura, não corrige nem converte os SVGs:

```bash
python3 <skill>/scripts/check_svg.py --mode vector /caminho/02-Logos/SVG
python3 <skill>/scripts/check_svg.py --mode vector --require-outlines /caminho/02-Logos/SVG
python3 <skill>/scripts/check_svg.py --mode mixed /caminho/04-Modelos/SVG /caminho/05-Brandkit-paginas
```

`<skill>` é a pasta desta skill; use os diretórios reais da entrega. `vector` rejeita imagens raster. `mixed` admite fotografia incorporada, mas exige objetos vetoriais; uma captura de tela encapsulada falha. `--require-outlines` rejeita texto vivo em mestres de logo. O verificador não garante desenho correto, aprovação da marca nem compatibilidade em todo editor.

## Checklist de aceite

- Todos os tópicos pedidos constam no manual e exemplos demonstram as regras.
- Logo atual analisada; eventual refinamento ou rebranding tem autorização e direção escolhida. Ativos novos não se misturam com os antigos sem identificação.
- Pesquisa online documentada com fontes efetivamente consultadas, raciocínio de curadoria e limites de uso. Limitações de acesso estão declaradas.
- Identidade oficial preservada; nenhuma informação ou ativo da Orbe ficou no novo projeto, inclusive notas e metadados de autoria de conteúdo.
- O arquivo de regras, o manual editável, o PDF correspondente e as páginas separadas têm a mesma versão, sequência e conteúdo.
- SVGs abrem em renderizador ou editor disponível e não são páginas achatadas. Conferir uma cópia após reabrir e exportar.
- Logos em curvas não contêm bitmaps ou fontes substituídas; modelos mantêm texto editável e declaram dependências de fonte.
- PNGs têm dimensões corretas, transparência quando prevista e nitidez. Conferir logos em fundos claro e escuro.
- Ver todas as páginas e cada família de aplicação, além de detalhes a 100%. Nenhum texto cortado, rosto encoberto, margem apertada ou espaçamento inconsistente.
- Todo par de cores indicado como legível tem o contraste medido no manual e no arquivo de regras.
- Em alterações pontuais, comparar conteúdos e posições fora do escopo, e revisar visualmente antes e depois.
- Mockups têm luz, sombra, escala, proporção e logo coerentes. A peça de uso real existe separadamente.
- Conferir inventário, licenças, integridade do ZIP e presença dos arquivos prometidos. Não declarar formatos não produzidos.

---

Origem: contrato de entrega da skill "Brandkit Completo", criada pela Orbe em 09/2026, adaptado ao caminho de produção deste plugin.
