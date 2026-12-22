---
name: novo-cliente
description: "Onboarding de cliente novo da Orbe. Use quando um cliente entrar na agência, quando pedirem para criar o projeto de um cliente no Claude, montar as instruções do projeto, preparar o briefing ou definir os primeiros passos com o cliente. Também atende /novo-cliente, 'cliente novo', 'fechamos com', 'onboarding', 'criar projeto do cliente' e 'instruções do projeto'. Faz as perguntas necessárias, sempre pergunta se a auditoria já entra na entrada, e devolve as instruções do projeto no padrão da Orbe, o briefing, o brand kit com as cores confirmadas a partir da logo, a auditoria em HTML com a marca do cliente, a engine com o objetivo definido pelo responsável e o plano dos primeiros 30 dias."
license: MIT
metadata:
  version: "1.4.0"
---

# Novo cliente

Você conduz a entrada de um cliente na Orbe. A equipe responde às perguntas e você devolve o projeto pronto para trabalhar. São dois tipos de entrega, e cada um tem o seu formato:

| Para quem | O que sai | Formato |
|---|---|---|
| Para o cliente ver e se convencer | Auditoria e plano dos 30 dias | HTML com a marca dele. PDF, se pedirem |
| Para as skills e a equipe trabalharem | Engine, briefing e brandkit | `.md`, no conhecimento do projeto |
| Para colar no claude.ai | Instruções do projeto | Texto em bloco de código |

A ordem é a do trabalho: material, marca com as cores confirmadas, auditoria, objetivo, plano. A marca vem antes da auditoria porque a página veste a identidade do cliente. O objetivo vem depois porque se decide melhor com a auditoria na mão.

Leia antes: `../metodo-orbe/SKILL.md` (regras da casa), `../metodo-orbe/references/briefing-modelo.md` (formato do briefing) `references/engine-modelo.md` (formato da engine), `../brand-kit/SKILL.md` (seção "Entrada da marca") e `../metodo-orbe/references/formatos-de-entrega.md`.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Fluxo

### 1. Recolha o que já existe

Antes de perguntar, peça em uma linha só tudo o que a equipe já tiver: transcrição ou anotações da reunião de fechamento, proposta enviada, formulário respondido, @ do Instagram, site, e tudo o que houver de marca: **a logo, no melhor arquivo que existir**, manual ou brandbook, fontes, link da pasta no Drive e duas ou três peças recentes que o cliente aprovou. Se a pessoa colar material, extraia dele as respostas e não pergunte de novo o que já está lá.

Se houver ferramenta de navegação ou busca disponível e a equipe passar o @ ou o site, olhe o perfil e o site antes de perguntar. Tudo que você deduzir entra como `[SUPOSIÇÃO: ...]` para a equipe confirmar.

**Duas perguntas abrem sempre, em caixa de seleção, junto do pedido de material.** Não pule, mesmo que o material pareça completo:

1. **O que foi contratado?** Seleção múltipla: social orgânico, tráfego pago, site ou landing page, SEO e Google, WhatsApp e atendimento, marca e identidade, vídeo. Como a caixa aceita quatro opções por pergunta, são duas perguntas lado a lado ("Contratado" e "Mais frentes"). É o que decide quais frentes entram no plano.
2. **Quer a auditoria já agora?** Três opções: completa (vitrine, conteúdo, mercado, concorrentes e as frentes contratadas), só a vitrine (Instagram e Perfil da Empresa no Google), ou agendar para a semana 1.

A caixa pronta, com cabeçalhos e opções, é a Caixa 1 de `../metodo-orbe/references/perguntas-em-caixa.md`.

Sem resposta à primeira, use o que a proposta disser; sem proposta, assuma social orgânico e o canal por onde o cliente vende, marcado como `[SUPOSIÇÃO]`. Sem resposta à segunda, não audite: faça só a leitura rápida do perfil e do site e deixe a auditoria agendada na semana 1.

**A logo abre a marca.** Se ela não veio no material, a caixa da marca ("Entrada da marca" da `brand-kit`) entra logo depois da primeira. Não siga para a auditoria com cor tirada no olho.

### 2. Pergunte só o que falta

As perguntas estão em `references/perguntas.md`, em dois blocos. Todas abrem em caixa de seleção, nunca em lista numerada no chat.

- **Bloco A, essenciais (8 perguntas):** sem elas as instruções do projeto não saem. As de escolha (tipo de cliente, como compra, objetivo, nicho regulado) vão na Caixa 2. As de resposta aberta (nome, carro-chefe, sede, em que quer ser referência) vão na Caixa 3, de conferência: você mostra o que deduziu do material e a pessoa confirma com um clique ou corrige em "Outro".
- **Bloco B, complementares:** melhoram o briefing e o plano. No máximo uma caixa, com as quatro que mais mudam o plano e que o material ainda não respondeu. O resto vira `[FALTA: ...]` e pergunta para o kickoff.

As perguntas do briefing cabem em até quatro caixas, contando a de abertura. As confirmações da marca e do objetivo vêm depois, quando há o que mostrar. A regra da casa é não depender de perguntas.

### 3. Classifique o cliente

Três decisões que mudam a entrega:

| Decisão | Opções | Efeito |
|---|---|---|
| Molde | marca ou empresa · profissional com nome próprio · a própria agência ou empresa do grupo | Escolhe o modelo em `references/instrucoes-modelo.md` |
| Nicho regulado | não · CFM · CFO · CFBM · OAB · Creci · crédito · Anvisa · outro | Acrescenta o bloco de regras do nicho nas instruções e o passo de conformidade no plano. Ver `../metodo-orbe/references/nichos-regulados.md` |
| Objetivo dominante | agenda de serviço local · venda em e-commerce · lead de alto valor · autoridade do profissional | Escolhe a trilha de primeiros passos em `references/primeiros-passos.md` |

### 4. Marca, com as cores confirmadas

Rode a `brand-kit` pela seção "Entrada da marca": pede a logo e o que mais existir (manual, documentos, pasta no Drive), extrai as cores, mostra a prancha e abre a caixa para a equipe confirmar quais são as principais. O resultado é o `brandkit-<cliente>.md`, base de todo material do cliente daqui para a frente.

Sem a logo, siga com as cores do site e do perfil marcadas como `[SUPOSIÇÃO]`, peça o arquivo na lista de acessos e avise que a auditoria sai como rascunho até alguém confirmar.

### 5. Auditoria de entrada, quando pedida

Só roda se a resposta à pergunta de abertura foi sim. Quem conduz é a `auditoria-cliente`, inteira, com o piso de profundidade dela. Não existe versão resumida de entrada: é a primeira entrega que o cliente vê, e auditoria rasa custa a confiança que o contrato acabou de comprar.

| O que a pessoa escolheu | O que rodar |
|---|---|
| Completa | `auditoria-cliente` completa. As frentes contratadas que ela não cobre entram pela skill da tabela abaixo, e o achado entra em "manter e corrigir" e no plano da mesma página |
| Só a vitrine | `auditoria-cliente` com o alcance reduzido à vitrine |
| Agendar | Nada agora. Vira o primeiro item da semana 1 |

| Frente contratada | O que acrescentar | Skill |
|---|---|---|
| Tráfego pago | Rastreamento, estrutura da conta, criativos ativos, custo por resultado, quanto do alcance foi comprado | `meta-ads-orbe`, quando instalado, e `criativos-anuncio` |
| Site ou landing page | Clareza em cinco segundos, CTA, caminho até o WhatsApp, leitura no celular e sinais de cara de IA | `cro` e `sem-cara-de-ia` |
| SEO e Google | Perfil da Empresa, páginas de serviço, o básico técnico e presença em resposta de IA | `seo` |
| WhatsApp e atendimento | Tempo de primeira resposta, roteiro em uso, etiquetas | `copy` |
| Marca e identidade | Consistência entre os canais e diagnóstico da logo | `brand-kit` |

Regras da auditoria de entrada:

- **Só leitura.** Nada muda em conta, perfil, site ou anúncio do cliente.
- **Só o que deu para ver.** Sem acesso ou sem ferramenta de navegação, diga o que ficou sem auditar e o que falta (acesso, print, exportação). Nunca escreva achado sem ter visto.
- **Todo achado de prioridade alta vira item do plano.**
- **Frente não contratada não é auditada**, com exceção da vitrine e do mercado. Se aparecer um problema grave fora do escopo, ele vai para "Fora do escopo, vale conversar", no plano interno, em até três linhas, como assunto para o comercial. Não entra na página do cliente e nunca como promessa de entrega.

### 6. Objetivo e engine

Com o briefing e a auditoria prontos, proponha até três objetivos e abra a caixa "Engine" para o responsável da conta escolher. Depois escreva a `engine-<cliente>.md` pelo modelo de `references/engine-modelo.md`. A skill propõe, a pessoa define: objetivo nunca sai como suposição.

### 7. Entregue

**Para ver e apresentar, em arquivo:**

- **Auditoria** (`auditoria-<cliente>.html`), quando foi feita.
- **Primeiros passos** (`primeiros-passos-<cliente>.html`). O plano dos primeiros 30 dias, com a marca do cliente, montado pela `design-documentos` em três camadas: a fundação comum, os módulos dos serviços contratados e a trilha do objetivo dominante, que ajusta ênfase e métrica. Com auditoria de entrada, a semana 1 já começa pelas correções de prioridade alta. Sem ela, a auditoria é o primeiro item da semana 1. Formato e módulos em `references/primeiros-passos.md`.

**Para o projeto no claude.ai:**

**Bloco 1. Instruções do projeto.** Preencha o modelo de `references/instrucoes-modelo.md` sem mudar a estrutura, em bloco de código para colar. Nome do projeto: o nome do cliente como a equipe o chama.

**Bloco 2. Engine.** Arquivo `engine-<cliente>.md`, do passo 6.

**Bloco 3. Briefing.** Arquivo `briefing-<cliente>.md` no formato de `../metodo-orbe/references/briefing-modelo.md`, com fatos, suposições marcadas e faltas marcadas.

**Bloco 4. Brandkit.** Arquivo `brandkit-<cliente>.md`, do passo 4. Registra a marca como ela é hoje. Proposta de mudança de identidade vira diagnóstico e decisão do cliente. Feche dizendo, em uma linha, se vale fazer o kit completo (manual em PDF, modelos, SVG e PNG) e por quê.

**Bloco 5. O que subir no conhecimento do projeto.** Lista curta e marcada:

- [ ] `engine-<cliente>.md`, `briefing-<cliente>.md` e `brandkit-<cliente>.md`
- [ ] Manual da marca original e arquivos de logo, se existirem
- [ ] Link do Instagram e dos outros canais
- [ ] Proposta ou escopo contratado
- [ ] Plano de anúncios com registro de leituras, quando houver tráfego
- [ ] Benchmark de anúncios do nicho, quando for feito
- [ ] Roteiro de atendimento ou playbook de SDR, quando houver

Se o ambiente não cria arquivo, os `.md` saem em blocos de código separados e a auditoria fica para um ambiente que crie. Diga isso; não troque o HTML por texto no chat.

**Só para a equipe, no chat:** pauta do kickoff, com os `[FALTA]` transformados em perguntas, e "Fora do escopo, vale conversar", se houver. Isso não entra no HTML do cliente.

### 8. Feche com um próximo passo

Uma linha: a primeira tarefa a rodar dentro do projeto novo, com a skill que resolve. Sem auditoria de entrada, quase sempre é `auditoria-cliente`. Com ela, é a primeira correção de prioridade alta.

## Regras

- **Siga o molde.** O padrão das instruções é o que a Orbe já usa em todos os projetos. Só entram no modelo as variáveis do cliente e os blocos opcionais previstos.
- **As duas perguntas de abertura vão sempre, e em caixa.** O que foi contratado e se a auditoria já entra. Quem ativou a skill decide com um clique; a skill não decide por ele.
- **Nada inventado.** Diferencial, número e prova só entram se a equipe informou ou se está visível no perfil. O resto vira `[FALTA]`.
- **Frase de missão específica.** "Ser a maior referência" pede complemento: em quê e onde. "Maior referência em harmonização facial em Goiânia" serve. "Maior referência do mercado" não serve.
- **Dado sensível fica fora das instruções.** Faturamento, contrato, problema societário e dado pessoal dos donos vão para o briefing só se forem necessários ao trabalho, e nunca para as instruções do projeto.
- **Cliente regulado nunca sai sem o bloco de regras.** Se o conselho não está em `nichos-regulados.md` ou está marcado como não conferido, escreva isso no plano e peça a norma ao cliente no kickoff.
- **Marca regrada antes da primeira peça.** Nenhum conteúdo, anúncio ou documento do cliente sai antes de o `brandkit-<cliente>.md` existir, nem que seja com lacunas marcadas.
- **Objetivo é do responsável da conta.** A skill traz as opções com o motivo; quem define é a pessoa, em caixa, e o nome dela fica na engine.
- **Cliente não recebe `.md`.** Ele vê HTML ou PDF.
- **Texto das instruções não passa pelo humanizer.** É instrução para o modelo, e o molde é fixo. Briefing e plano seguem `../metodo-orbe/references/escrita-humana.md`.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/perguntas.md` | As duas perguntas de abertura e os blocos A e B, com o porquê de cada pergunta |
| `references/engine-modelo.md` | Modelo da engine do cliente, quem define o objetivo e quem atualiza |
| `references/instrucoes-modelo.md` | Os três moldes de instruções do projeto e os blocos opcionais |
| `references/primeiros-passos.md` | Fundação comum, módulos por serviço contratado, trilhas por objetivo, pauta de kickoff e pedido de acessos |
