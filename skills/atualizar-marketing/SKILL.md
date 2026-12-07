---
name: atualizar-marketing
description: "Pesquisa de mercado e autoatualização do plugin orbe-marketing. Use quando pedirem para atualizar o plugin de marketing, pesquisar o que mudou no mercado, checar mudanças do Instagram, TikTok, WhatsApp, Google ou das respostas de IA, revisar tendências, conferir normas de nicho regulado, ou digitarem /atualizar-marketing. Pesquisa fontes primárias, compara com o que as skills afirmam hoje, propõe as mudanças com diff para aprovação e registra a rodada."
license: MIT
metadata:
  version: "1.3.0"
---

# Atualizar marketing

O que este plugin sabe sobre plataforma, busca e consumidor perde validade. Esta rotina pesquisa o mercado, compara com o que está escrito e propõe as mudanças. Ela também muda a forma de atuar: quando um fato novo derruba uma regra de alguma skill, a regra entra no diff junto com o fato.

Nada é aplicado sem aprovação. O produto da rotina é um diff por arquivo, com fonte.

Leia antes: `../metodo-orbe/SKILL.md` (regras 4 e 5: número sem fonte não existe, nada inventado).

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## O que muda e com que frequência

| Arquivo | Volatilidade | Vence em | O que conferir |
|---|---|---|---|
| `metodo-orbe/references/estado-do-mercado.md` | Alta | 45 dias | Sinais de ranqueamento, formatos, limites, recursos novos, busca e IA, WhatsApp, TikTok, regulação |
| `criar-conteudo/references/reels.md` e `carrosseis.md` | Alta | 60 dias | Duração, formato, recursos e o que as plataformas dizem distribuir |
| `criar-conteudo/references/ganchos.md` | Média | 90 dias | Padrões de gancho saturados e novos, a partir do que venceu na carteira |
| `seo/references/busca-por-ia.md` | Alta | 60 dias | Resumos de IA, Modo IA, quais assistentes usam quais índices, orientações oficiais |
| `seo/references/seo-local.md` | Média | 120 dias | Perfil da Empresa no Google, avaliações, recursos novos e retirados |
| `seo/references/auditoria-tecnica.md` | Média | 180 dias | Core Web Vitals, diretrizes de rastreamento e marcação |
| `metodo-orbe/references/nichos-regulados.md` | Média | 120 dias | Normas de CFM, CFO, CFBM, OAB, Cofeci, Anvisa e políticas de anúncio. Prioridade para os itens marcados [NC] |
| `criativos-anuncio/SKILL.md` | Média | 90 dias | Specs e limites de texto por posicionamento. O estado da plataforma vem do `meta-ads-orbe` |
| `novo-cliente/references/instrucoes-modelo.md` | Baixa | sob demanda | Só quando a Orbe mudar o padrão dos projetos |
| `brand-kit/references/entregaveis-e-qa.md` | Baixa | 180 dias | Tamanhos de peça por canal, contra `estado-do-mercado.md` |
| `brand-kit/references/exemplo-brandkit-orbe.md` | Média | sob demanda | Só quando a Orbe revisar a própria identidade |
| `perguntas-em-caixa.md` | Média | 90 dias | Nome e limites da ferramenta de perguntas em cada ambiente (Claude Code, Cowork, chat) e as caixas que a equipe pediu para mudar |
| `montar-arte/references/adobe.md`, `photocraft.md`, `canva-e-figma.md` | Alta | 30 dias | Versão e maturidade do PhotoCraft, abertura do MCP local da Adobe, ferramentas dos conectores do Canva e da Figma, regra de licença, e o que a equipe relatou ao usar cada rota |
| `vicios-de-ia.md` | Alta | 30 dias | Vícios novos que a equipe pegou em revisão e o que mudou nos geradores de texto e de imagem |
| `sem-cara-de-ia/references/sinais.md`, `visuais.md`, `video-antes-e-depois.md` | Média | 90 dias | Repositório heydamir/unslop: sinais, passadas e scripts novos |
| `arte/references/linguagens-visuais.md` | Média | 90 dias | Referências de alto padrão salvas pela equipe no trimestre |
| `framework-orbe.md`, `escrita-humana.md`, `psicologia.md`, `design-documentos/*`, demais de `brand-kit/*` | Baixa | 365 dias | Só com aprendizado interno ou mudança de método |

As fontes de cada frente estão em `references/fontes.md`.

## Rotina

### 1. Levante o que venceu

Leia a primeira linha de cada referência (`> Verificado em DD/MM/AAAA · vX.Y · volatilidade: ...`). Liste os arquivos vencidos pela tabela acima e os itens marcados `[FALTA]`, `[NC]` e `[S]` que ainda não foram conferidos na origem. Leia também `references/registro-de-rodadas.md` para saber o que a rodada anterior deixou aberto.

Se o usuário pediu um tema específico ("o que mudou no Instagram?"), restrinja a rodada a ele.

### 2. Pesquise

Para cada frente vencida, busque nas fontes de `references/fontes.md`, sempre com o mês e o ano atuais na busca. Faça as buscas em lote. Regras:

- **Primária primeiro.** A plataforma, o órgão, o porta-voz oficial em canal próprio. Fonte secundária serve para achar a primária e para medição independente com amostra declarada.
- **Todo número com amostra, período e data.** Sem isso, não entra.
- **Não serve de fonte:** texto sem autor ou data, lista de "tendências" sem dado, conteúdo de ferramenta vendendo o próprio recurso sem amostra, conteúdo gerado por IA, print sem origem.
- **Duas fontes independentes** para qualquer afirmação que mude uma regra de trabalho. Com uma só, o fato entra marcado [S] e a regra não muda.
- **Brasil primeiro.** Recurso anunciado lá fora só vale como "disponível" com confirmação de que chegou ao Brasil e em português.

### 3. Escute a carteira

A melhor fonte é interna. Se houver acesso, recolha dos projetos de cliente ou pergunte à equipe:

- Quais peças mais geraram envio, salvamento, mensagem e venda nos últimos 30 a 60 dias, com formato, tipo de conteúdo e gancho.
- O que parou de funcionar.
- Reprovações de anúncio e notificações de conselho.

Padrão que se repete em três clientes ou mais vira proposta de mudança marcada [C], leitura da casa.

### 4. Compare

Classifique cada afirmação conferida:

| Categoria | O que fazer |
|---|---|
| Confirmado | Só atualizar a data de verificação |
| Mudou | Reescrever o trecho, com a fonte nova |
| Novo | Acrescentar, com fonte e data |
| Sem confirmação | Rebaixar para [S] ou remover, dizendo por quê |
| Derruba uma regra | Propor a mudança no fato e em cada skill que usa a regra |

A última linha é a que faz o plugin evoluir. Depois de achar um fato que mudou, busque nas skills onde ele é usado (por exemplo, com uma busca de texto pela palavra-chave nos arquivos do plugin) e proponha a correção em todos os lugares.

### 5. Proponha o diff

Entregue um relatório curto, nesta ordem:

1. **O que mudou no mercado**, em até dez linhas, do mais importante para o menos.
2. **O que muda na forma de trabalhar**, em linguagem de equipe: "passamos a...", "paramos de...".
3. **Diff por arquivo:** trecho atual, trecho novo, fonte com link e data.
4. **O que conferi e não mudou.**
5. **O que não consegui conferir** e fica para a próxima.

Espere a aprovação, pedida em caixa de seleção: aplicar tudo, só os arquivos marcados, ou nada. Silêncio não aprova.

### 6. Aplique o aprovado

- Edite os arquivos, atualize o cabeçalho (`Verificado em` e versão do arquivo) e acrescente uma linha no changelog do arquivo.
- Acrescente a rodada em `references/registro-de-rodadas.md`.
- Suba a versão do plugin em `.claude-plugin/plugin.json` (correção de fato: terceiro dígito; regra de trabalho nova: segundo dígito) e registre no changelog do `README.md`.
- Rode `python3 scripts/validar.py` e `bash scripts/empacotar.sh`.

**Onde aplicar:** a fonte da verdade é o repositório `orbecmc-art/orbe-marketing`. Com acesso ao repositório, faça as mudanças em um branch, com um commit por rodada, e avise que o pacote novo está em `dist/`. Sem acesso (uso no claude.ai ou no Cowork, onde os arquivos da skill são somente leitura), entregue os arquivos alterados completos e o relatório, e diga que alguém com acesso ao repositório precisa aplicar e reinstalar o plugin.

## Cadência

| Quando | Tempo | O que |
|---|---|---|
| Mensal | 20 a 30 min | Rodada completa do que venceu, mais a escuta da carteira |
| Trimestral | 40 min | Nichos regulados, SEO local e técnico, revisão dos itens [S] e [NC] |
| Quando algo quebrar | na hora | O arquivo afetado: alcance caiu em toda a carteira, recurso sumiu, norma nova |

Se o ambiente permitir tarefa agendada, ofereça uma vez agendar a rodada mensal. A tarefa agendada pesquisa e monta o diff; a aplicação continua esperando aprovação.

## Regras

- Rodada sem mudança também é resultado. Diga "conferido, nada mudou" e atualize as datas.
- Nunca troque um fato com fonte por um sem fonte, por mais recente que pareça.
- Nunca apague o registro de uma regra antiga sem dizer no changelog por que ela saiu.
- Tendência é hipótese. Só vira regra de trabalho depois de teste na carteira ou de confirmação primária.
- Dado de cliente usado na escuta da carteira entra no plugin sem nome do cliente.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/fontes.md` | Fontes primárias e secundárias por frente, e consultas prontas |
| `references/registro-de-rodadas.md` | Histórico das rodadas e pendências |
