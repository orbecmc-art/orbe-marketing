# Formatos de entrega

> Verificado em 22/12/2026 · v1.0 · volatilidade: baixa

Regra da casa número 10. Antes de gerar o arquivo, responda uma pergunta: **quem vai abrir isto?**

- **Uma pessoa vai ver, apresentar ou decidir com base nisto:** HTML com a marca do cliente. É o padrão para auditoria, diagnóstico, pesquisa de mercado, estratégia, calendário, plano e relatório.
- **As skills e a equipe vão ler para trabalhar:** `.md`. É o formato da engine, do briefing e do brandkit, que ficam no conhecimento do projeto.

Entregar `.md` para o cliente ver é erro, mesmo com o conteúdo certo. Ele abre como texto cru, sem marca, sem gráfico e sem hierarquia.

## Qual arquivo sai de cada pedido

| Entrega | Formato padrão | Também pode sair em | Quem monta |
|---|---|---|---|
| Auditoria do cliente | HTML com a marca dele, gráficos e perfil de hoje ao lado do ideal | PDF, se pedirem | `auditoria-cliente` |
| Diagnóstico só da vitrine, pesquisa de mercado e concorrentes para apresentar | HTML | PDF, se pedirem | `auditoria-cliente`, com o alcance reduzido |
| Estratégia de conteúdo, calendário e plano dos 30 dias para o cliente | HTML | PDF; planilha, quando a equipe for preencher | `design-documentos` |
| Relatório mensal | HTML para apresentar | PDF para arquivar ou mandar por mensagem | `design-documentos` |
| Proposta, contrato, documento para assinar | PDF | HTML para apresentar antes | `design-documentos` |
| Manual da marca, e-book, material para imprimir | PDF | HTML de origem | `brand-kit`, `design-documentos` |
| Confirmação de cores da marca | Prancha em HTML | | `brand-kit` |
| Arte de rede social | PNG no tamanho do canal | Arquivo em camadas | `arte`, `montar-arte` |
| Roteiro, legenda, texto de anúncio avulso | No próprio chat, pronto para copiar | HTML, quando for um lote para o cliente aprovar | `criar-conteudo`, `criativos-anuncio` |
| Lista, registro ou controle que alguém vai preencher | Planilha (`.xlsx`) | | |
| Engine, briefing, brandkit, benchmark de trabalho | `.md` | | `novo-cliente`, `brand-kit`, `inteligencia-mercado` |
| Instruções do projeto | Texto em bloco de código, para colar | | `novo-cliente` |

Formato que a pessoa pediu vence a tabela.

## Precisa perguntar?

Quase nunca. O padrão sai direto, e a resposta fecha com uma linha: "Se quiser em PDF, eu gero deste mesmo arquivo." Abra a caixa "Formato" só quando o pedido traz sinal dos dois lados, por exemplo apresentar na reunião e também imprimir.

Sinais de PDF: imprimir, assinar, anexar em e-mail, mandar no WhatsApp, "documento". O WhatsApp entrega HTML como anexo que nem todo celular abre bem.

## O que o HTML precisa ter

1. **Um arquivo só.** Fontes, imagens e estilo dentro dele. Abre com dois cliques, sem internet e sem instalar nada.
2. **A marca do cliente**, tirada do brandkit com cores confirmadas. Sem brandkit, rode antes a "Entrada da marca" da `brand-kit`.
3. **Uma ideia por tela.** Título que já diz a conclusão, e não o nome do assunto.
4. **Gráfico quando houver comparação.** Barra para tamanho, linha para tempo, matriz para "quem tem o quê". O número do gráfico é o mesmo do texto. Dado que cabe em uma frase fica na frase.
5. **Celular.** Muita gente abre pelo telefone. Confira em 390 px e em 1280 px.
6. **Nada com cara de IA.** Passe pela frente de tela de `vicios-de-ia.md` e pelo checklist de `../../design-documentos/references/qa-visual.md`.

PDF sai do HTML pelo script `../../design-documentos/scripts/html_para_pdf.py`. Assim os dois dizem a mesma coisa.

## Nome do arquivo

`<tipo>-<cliente>.html`, como `auditoria-<cliente>.html`. Relatório e pesquisa levam mês e ano no fim. Nada de "final", "v2 revisado" ou data no começo.

## Depois da entrega visual

O que virou decisão também entra na engine do cliente, em `.md`, com a data. O HTML convence a pessoa; a engine faz a próxima skill trabalhar com o que foi decidido. Modelo em `../../novo-cliente/references/engine-modelo.md`.
