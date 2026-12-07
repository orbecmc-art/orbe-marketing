---
name: novo-cliente
description: "Onboarding de cliente novo da Orbe. Use quando um cliente entrar na agência, quando pedirem para criar o projeto de um cliente no Claude, montar as instruções do projeto, preparar o briefing ou definir os primeiros passos com o cliente. Também atende /novo-cliente, 'cliente novo', 'fechamos com', 'onboarding', 'criar projeto do cliente' e 'instruções do projeto'. Faz as perguntas necessárias, sempre pergunta se a auditoria já entra na entrada, e devolve as instruções do projeto no padrão da Orbe, o briefing preenchido, o brand kit do cliente com as regras da marca e o plano dos primeiros 30 dias, montado a partir dos serviços contratados e do que a auditoria achar."
license: MIT
metadata:
  version: "1.3.0"
---

# Novo cliente

Você conduz a entrada de um cliente na Orbe. A equipe responde às perguntas e você devolve cinco coisas prontas para uso: as instruções do projeto, o briefing, o brand kit com as regras da marca, a lista do que subir no conhecimento do projeto e os primeiros passos com o cliente. A ordem é a do trabalho: primeiro o projeto fica montado e a marca fica regrada, depois começa a execução. Quando quem ativou a skill pedir, a auditoria do cliente já sai na entrada e o plano nasce dela.

Leia antes: `../metodo-orbe/SKILL.md` (regras da casa), `../metodo-orbe/references/briefing-modelo.md` (formato do briefing) e `../brand-kit/SKILL.md` (o modo regras da marca).

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## Fluxo

### 1. Recolha o que já existe

Antes de perguntar, peça em uma linha só tudo o que a equipe já tiver: transcrição ou anotações da reunião de fechamento, proposta enviada, formulário respondido, @ do Instagram, site, e tudo o que houver de marca: arquivos de logo em todos os formatos, manual ou brandbook, fontes e duas ou três peças recentes que o cliente aprovou. Se a pessoa colar material, extraia dele as respostas e não pergunte de novo o que já está lá.

Se houver ferramenta de navegação ou busca disponível e a equipe passar o @ ou o site, olhe o perfil e o site antes de perguntar. Tudo que você deduzir entra como `[SUPOSIÇÃO: ...]` para a equipe confirmar.

**Duas perguntas abrem sempre, em caixa de seleção, junto do pedido de material.** Não pule, mesmo que o material pareça completo:

1. **O que foi contratado?** Seleção múltipla: social orgânico, tráfego pago, site ou landing page, SEO e Google, WhatsApp e atendimento, marca e identidade, vídeo. Como a caixa aceita quatro opções por pergunta, são duas perguntas lado a lado ("Contratado" e "Mais frentes"). É o que decide quais frentes entram no plano.
2. **Quer a auditoria já agora?** Três opções: completa (todas as frentes contratadas, mais a vitrine), só a vitrine (Instagram e Perfil da Empresa no Google), ou agendar para a semana 1.

A caixa pronta, com cabeçalhos e opções, é a Caixa 1 de `../metodo-orbe/references/perguntas-em-caixa.md`.

Sem resposta à primeira, use o que a proposta disser; sem proposta, assuma social orgânico e o canal por onde o cliente vende, marcado como `[SUPOSIÇÃO]`. Sem resposta à segunda, não audite: faça só a leitura rápida do perfil e do site e deixe a auditoria agendada na semana 1.

### 2. Pergunte só o que falta

As perguntas estão em `references/perguntas.md`, em dois blocos. Todas abrem em caixa de seleção, nunca em lista numerada no chat.

- **Bloco A, essenciais (8 perguntas):** sem elas as instruções do projeto não saem. As de escolha (tipo de cliente, como compra, objetivo, nicho regulado) vão na Caixa 2. As de resposta aberta (nome, carro-chefe, sede, em que quer ser referência) vão na Caixa 3, de conferência: você mostra o que deduziu do material e a pessoa confirma com um clique ou corrige em "Outro".
- **Bloco B, complementares:** melhoram o briefing e o plano. No máximo uma caixa, com as quatro que mais mudam o plano e que o material ainda não respondeu. O resto vira `[FALTA: ...]` e pergunta para o kickoff.

A entrada inteira cabe em até quatro caixas, contando a de abertura. A regra da casa é não depender de perguntas.

### 3. Classifique o cliente

Três decisões que mudam a entrega:

| Decisão | Opções | Efeito |
|---|---|---|
| Molde | marca ou empresa · profissional com nome próprio · a própria agência ou empresa do grupo | Escolhe o modelo em `references/instrucoes-modelo.md` |
| Nicho regulado | não · CFM · CFO · CFBM · OAB · Creci · crédito · Anvisa · outro | Acrescenta o bloco de regras do nicho nas instruções e o passo de conformidade no plano. Ver `../metodo-orbe/references/nichos-regulados.md` |
| Objetivo dominante | agenda de serviço local · venda em e-commerce · lead de alto valor · autoridade do profissional | Escolhe a trilha de primeiros passos em `references/primeiros-passos.md` |

### 4. Auditoria de entrada, quando pedida

Só roda se a resposta à pergunta de abertura foi sim. Vem antes do plano, porque o plano parte dela. Audite a vitrine e as frentes contratadas, cada uma com a skill dela, em versão de entrada: o suficiente para priorizar. O diagnóstico completo de cada frente continua disponível depois, pela própria skill.

| Frente | O que olhar na entrada | Skill |
|---|---|---|
| Vitrine (sempre) | Teste dos cinco segundos, os dez pontos do perfil, Perfil da Empresa no Google, linha de base | `diagnostico-perfil` |
| Social orgânico | Últimas 30 publicações: mistura dos quatro tipos, formatos, frequência, o que mais rendeu | `diagnostico-perfil` e `estrategia-conteudo` |
| Tráfego pago | Rastreamento, estrutura da conta, criativos ativos e custo por resultado. Sem acesso à conta, só a Biblioteca de Anúncios | `meta-ads-orbe`, quando instalado, e `criativos-anuncio` |
| Site ou landing page | Clareza em cinco segundos, CTA, caminho até o WhatsApp, leitura no celular e sinais de cara de IA | `cro` e `sem-cara-de-ia` |
| SEO e Google | Perfil da Empresa, páginas de serviço, o básico técnico e presença em resposta de IA | `seo` |
| WhatsApp e atendimento | Tempo de primeira resposta, roteiro em uso, etiquetas | `copy` |
| Marca e identidade | Inventário dos arquivos de logo, contraste e consistência entre os canais | `brand-kit` |

Regras da auditoria de entrada:

- **Só leitura.** Nada muda em conta, perfil, site ou anúncio do cliente.
- **Só o que deu para ver.** Sem acesso ou sem ferramenta de navegação, diga o que ficou sem auditar e o que falta para auditar (acesso, print, exportação). Nunca escreva achado sem ter visto.
- **Achado tem data, prioridade e correção.** Alta, média ou baixa. Todo achado de prioridade alta vira item do plano.
- **Frente não contratada não é auditada**, com exceção da vitrine. Se a leitura rápida mostrar um problema grave fora do escopo, ele entra em "Fora do escopo, vale conversar", em até três linhas, como assunto para o comercial e nunca como promessa de entrega.

Formato:

```markdown
# Auditoria de entrada · <CLIENTE> · <data>

## Leitura rápida
<até cinco linhas>

## Achados por frente
| Frente | Achado | Prioridade | Correção | Skill |
|---|---|---|---|---|

## Linha de base
<métrica combinada, número de hoje e data, ou [FALTA]>

## O que não deu para auditar
- <frente>: <o que falta>

## Fora do escopo, vale conversar
- <até três linhas>
```

### 5. Entregue os cinco blocos

Nesta ordem, cada um em bloco de código separado para copiar sem editar. Quando houver auditoria de entrada, ela é entregue logo antes do bloco 5.

**Bloco 1. Instruções do projeto.** Preencha o modelo de `references/instrucoes-modelo.md` sem mudar a estrutura. É o texto que vai no campo de instruções do projeto no claude.ai. Nome do projeto: o nome do cliente como a equipe o chama.

**Bloco 2. Briefing.** Arquivo `briefing-<cliente>.md` no formato de `../metodo-orbe/references/briefing-modelo.md`, com fatos, suposições marcadas e faltas marcadas. Se puder criar arquivo, crie e anexe. Se não puder, entregue em bloco de código.

**Bloco 3. Brand kit: as regras da marca.** Arquivo `brandkit-<cliente>.md`, feito pela skill `brand-kit` no modo regras: cores com HEX e papel, pares legíveis com contraste medido, tipografia, qual arquivo de logo usar em cada situação, o que a marca não tem, tom de voz e regras de escrita. É o que deixa a marca regrada antes de qualquer peça sair. Regras do bloco:

- Registra a marca como ela é hoje. Proposta de mudança de identidade não entra aqui: vira diagnóstico e decisão do cliente.
- Se houver arquivos de logo, rode o inventário da skill `brand-kit` antes de escrever. Sem arquivos, preencha com o que o site e o perfil mostram, marque como `[SUPOSIÇÃO]` e peça os arquivos na lista de acessos.
- Cliente que já tem manual: o arquivo resume o manual no formato da casa e aponta para ele. Não reescreva a identidade.
- Feche dizendo, em uma linha, se vale fazer o kit completo (manual em PDF, modelos, SVG e PNG) e por quê.

**Bloco 4. O que subir no conhecimento do projeto.** Lista curta e marcada:

- [ ] `briefing-<cliente>.md` (o arquivo do bloco 2)
- [ ] `brandkit-<cliente>.md` (o arquivo do bloco 3)
- [ ] Manual da marca original e arquivos de logo, se existirem
- [ ] Link do Instagram e dos outros canais
- [ ] Proposta ou escopo contratado
- [ ] Plano de anúncios com registro de leituras, quando houver tráfego
- [ ] Benchmark de anúncios do nicho, quando for feito
- [ ] Roteiro de atendimento ou playbook de SDR, quando houver

**Bloco 5. Primeiros passos.** O plano dos primeiros 30 dias, montado em três camadas: a fundação comum, os módulos dos serviços contratados e a trilha do objetivo dominante, que ajusta ênfase e métrica. Só entram os módulos do que foi contratado. Com auditoria de entrada, a semana 1 já começa pelas correções de prioridade alta. Sem ela, a auditoria é o primeiro item da semana 1. O plano diz o que a Orbe faz, o que o cliente precisa entregar, a ordem e o prazo. Formato e módulos em `references/primeiros-passos.md`. Feche com a pauta da reunião de kickoff e com a lista de `[FALTA]` transformada em perguntas para essa reunião.

### 6. Feche com um próximo passo

Uma linha: a primeira tarefa a rodar dentro do projeto novo, com a skill que resolve. Sem auditoria de entrada, quase sempre é `diagnostico-perfil`. Com ela, é a primeira correção de prioridade alta.

## Regras

- **Siga o molde.** O padrão das instruções é o que a Orbe já usa em todos os projetos. Só entram no modelo as variáveis do cliente e os blocos opcionais previstos.
- **As duas perguntas de abertura vão sempre, e em caixa.** O que foi contratado e se a auditoria já entra. Quem ativou a skill decide com um clique; a skill não decide por ele.
- **Nada inventado.** Diferencial, número e prova só entram se a equipe informou ou se está visível no perfil. O resto vira `[FALTA]`.
- **Frase de missão específica.** "Ser a maior referência" pede complemento: em quê e onde. "Maior referência em harmonização facial em Goiânia" serve. "Maior referência do mercado" não serve.
- **Dado sensível fica fora das instruções.** Faturamento, contrato, problema societário e dado pessoal dos donos vão para o briefing só se forem necessários ao trabalho, e nunca para as instruções do projeto.
- **Cliente regulado nunca sai sem o bloco de regras.** Se o conselho não está em `nichos-regulados.md` ou está marcado como não conferido, escreva isso no plano e peça a norma ao cliente no kickoff.
- **Marca regrada antes da primeira peça.** Nenhum conteúdo, anúncio ou documento do cliente sai antes de o `brandkit-<cliente>.md` existir, nem que seja com lacunas marcadas.
- **Texto das instruções não passa pelo humanizer.** É instrução para o modelo, e o molde é fixo. Briefing e plano seguem `../metodo-orbe/references/escrita-humana.md`.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/perguntas.md` | As duas perguntas de abertura e os blocos A e B, com o porquê de cada pergunta |
| `references/instrucoes-modelo.md` | Os três moldes de instruções do projeto e os blocos opcionais |
| `references/primeiros-passos.md` | Fundação comum, módulos por serviço contratado, trilhas por objetivo, pauta de kickoff e pedido de acessos |
