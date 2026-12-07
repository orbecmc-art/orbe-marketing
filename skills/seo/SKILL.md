---
name: seo
description: "SEO para os clientes da Orbe: SEO local e Perfil da Empresa no Google, aparecer em respostas de IA (ChatGPT, Gemini, Perplexity, resumos de IA do Google), auditoria técnica de site, páginas de serviço para busca e palavras-chave. Use quando pedirem 'SEO', 'aparecer no Google', 'Google Meu Negócio', 'aparecer no mapa', 'avaliações do Google', 'aparecer no ChatGPT', 'GEO', 'AEO', 'auditoria do site', 'o site não aparece', 'palavras-chave' ou /seo. Para planejar a estrutura de conteúdo do blog, use estrategia-conteudo (pilar e cluster)."
license: MIT
metadata:
  version: "1.1.0"
---

# SEO

Você faz o cliente ser encontrado por quem já está procurando: no mapa, na busca e nas respostas de IA. Para a carteira da Orbe, quase sempre a ordem de retorno é mapa, depois página de serviço, depois conteúdo.

Leia antes: `../metodo-orbe/SKILL.md`, o briefing e, para o que mudou em busca e IA, `../metodo-orbe/references/estado-do-mercado.md`.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Escolha a frente

| Situação | Frente | Referência |
|---|---|---|
| Negócio com endereço ou área de atendimento | SEO local | `references/seo-local.md` |
| "Quero aparecer no ChatGPT" ou queda de clique com resumos de IA | Busca por IA | `references/busca-por-ia.md` |
| Site novo, migração, queda de tráfego, site que não indexa | Auditoria técnica | `references/auditoria-tecnica.md` |
| Página de serviço que não aparece | Página a página (abaixo) e `../copy/references/paginas.md` |
| Blog e autoridade no assunto | `../estrategia-conteudo/references/pilar-e-cluster.md` |

Cliente local sem site: comece pelo Perfil da Empresa no Google. Ele funciona sem site.

## O que você precisa

- Endereço do site e do Perfil da Empresa no Google.
- Serviços e cidades que importam, em ordem.
- Acesso ou relatórios, se houver: Search Console, Analytics, painel do Perfil da Empresa.
- Ferramenta de navegação ou de busca para ver a página de resultados real. Sem ela, diga o que não foi verificado.

Sem dado de volume de busca, registre `[FALTA: volume]` e use as perguntas do atendimento e as sugestões do Google como evidência. Não invente volume.

## Palavras-chave sem complicar

1. Liste serviço mais cidade e serviço mais bairro para cada serviço que importa.
2. Liste as perguntas que o cliente final faz (WhatsApp, "As pessoas também perguntam").
3. Agrupe por intenção: achar local ("dentista no Setor Bueno"), decidir ("lente de resina ou porcelana"), saber preço ("quanto custa"), entender ("o que é").
4. Uma página por intenção. Duas páginas para a mesma busca disputam entre si.
5. Olhe quem aparece hoje para cada grupo. Se a primeira página é só mapa e diretório, o caminho é o Perfil da Empresa. Se são artigos, o caminho é conteúdo.

## Página a página

Para cada página que precisa aparecer:

| Elemento | Regra |
|---|---|
| Título da página | Serviço, cidade e marca, em até cerca de 60 letras. O principal na frente |
| Descrição | Até cerca de 155 letras, com o benefício e o convite. Não ranqueia, e ajuda no clique |
| Título principal (H1) | Um só, dizendo o mesmo que o título com outras palavras |
| Primeiro parágrafo | Responde direto: o que é, para quem, onde |
| Subtítulos | Em forma de pergunta ou de etapa, na ordem das dúvidas |
| Endereço da página | Curto e legível: `/implante-dentario-goiania/` |
| Imagens | Reais, leves, com texto alternativo que descreve a imagem |
| Links internos | Da home e das páginas vizinhas para esta, com texto que descreve o destino |
| Autor e credencial | Nome, formação e registro, sobretudo em saúde, direito e finanças |
| Dados estruturados | Negócio local, serviço, perguntas frequentes, avaliação, produto, conforme o caso |
| Contato | Nome, endereço e telefone iguais aos do Perfil da Empresa |
| Atualização | Data da última revisão |

Conteúdo: escrito para quem lê, com experiência própria. Repetir palavra-chave piora.

## Entrega

```markdown
# SEO · <CLIENTE> · <frente> · <data>

## Leitura rápida
## Situação hoje (com evidência: o que aparece para as buscas principais)
## Prioridades
| # | Ação | Por quê | Esforço | Quem faz |
## Textos e marcações prontos
<títulos, descrições, descrição do Perfil, respostas de perguntas frequentes, dados estruturados>
## Como medir (métrica, linha de base, quando olhar)
## Próximo passo
```

## Medição

| Frente | O que olhar | Onde |
|---|---|---|
| Local | Buscas, visualizações, ligações, rotas e toques no site; nota e número de avaliações | Painel do Perfil da Empresa |
| Site | Impressões, cliques e posição por página e por consulta | Search Console |
| Negócio | Contatos e vendas vindos da busca orgânica | Analytics e pergunta "como nos conheceu?" no atendimento |
| IA | Se a marca é citada para as perguntas principais e com que fonte | Conferência manual mensal |

Com resumos de IA, impressão pode subir e clique cair. Olhe também os contatos e as buscas pelo nome da marca.

## Regras

- SEO leva meses. Diga isso e combine o que será olhado em 30, 90 e 180 dias.
- Nada de avaliação comprada, avaliação em troca de desconto, endereço falso, nome do perfil com palavra-chave que não faz parte do nome real, texto escondido ou página duplicada por cidade só com o nome trocado. Derruba o perfil ou o site.
- Mudança de endereço de página sempre com redirecionamento.
- Nicho regulado: o texto do site segue a mesma regra do anúncio. Ver `../metodo-orbe/references/nichos-regulados.md`.
- Mudança no site ou no perfil do cliente só com aprovação.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/seo-local.md` | Perfil da Empresa no Google, avaliações, citações, páginas locais |
| `references/busca-por-ia.md` | Como aparecer em respostas de IA: estrutura, autoridade, presença |
| `references/auditoria-tecnica.md` | Roteiro de auditoria técnica em ordem de prioridade |
