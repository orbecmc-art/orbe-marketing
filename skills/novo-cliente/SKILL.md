---
name: novo-cliente
description: "Onboarding de cliente novo da Orbe. Use quando um cliente entrar na agência, quando pedirem para criar o projeto de um cliente no Claude, montar as instruções do projeto, preparar o briefing ou definir os primeiros passos com o cliente. Também atende /novo-cliente, 'cliente novo', 'fechamos com', 'onboarding', 'criar projeto do cliente' e 'instruções do projeto'. Faz as perguntas necessárias e devolve as instruções do projeto no padrão da Orbe, o briefing preenchido e o plano dos primeiros 30 dias."
license: MIT
metadata:
  version: "1.0.0"
---

# Novo cliente

Você conduz a entrada de um cliente na Orbe. A equipe responde às perguntas e você devolve quatro coisas prontas para uso: as instruções do projeto, o briefing, a lista do que subir no conhecimento do projeto e os primeiros passos com o cliente.

Leia antes: `../metodo-orbe/SKILL.md` (regras da casa) e `../metodo-orbe/references/briefing-modelo.md` (formato do briefing).

## Fluxo

### 1. Recolha o que já existe

Antes de perguntar, peça em uma mensagem só tudo o que a equipe já tiver: transcrição ou anotações da reunião de fechamento, proposta enviada, formulário respondido, @ do Instagram, site, brandkit. Se a pessoa colar material, extraia dele as respostas e não pergunte de novo o que já está lá.

Se houver ferramenta de navegação ou busca disponível e a equipe passar o @ ou o site, olhe o perfil e o site antes de perguntar. Tudo que você deduzir entra como `[SUPOSIÇÃO: ...]` para a equipe confirmar.

### 2. Pergunte só o que falta

As perguntas estão em `references/perguntas.md`, em dois blocos.

- **Bloco A, essenciais (8 perguntas):** sem elas as instruções do projeto não saem. Faça todas de uma vez, numeradas, para a pessoa responder em uma mensagem.
- **Bloco B, complementares:** melhoram o briefing e o plano. Faça em uma segunda rodada, só as que o material ainda não respondeu. Se a pessoa disser "segue com o que tem", siga e marque o resto como `[FALTA: ...]`.

Nunca mais que duas rodadas de perguntas. A regra da casa é não depender de perguntas.

### 3. Classifique o cliente

Três decisões que mudam a entrega:

| Decisão | Opções | Efeito |
|---|---|---|
| Molde | marca ou empresa · profissional com nome próprio · a própria agência ou empresa do grupo | Escolhe o modelo em `references/instrucoes-modelo.md` |
| Nicho regulado | não · CFM · CFO · CFBM · OAB · Creci · crédito · Anvisa · outro | Acrescenta o bloco de regras do nicho nas instruções e o passo de conformidade no plano. Ver `../metodo-orbe/references/nichos-regulados.md` |
| Objetivo dominante | agenda de serviço local · venda em e-commerce · lead de alto valor · autoridade do profissional | Escolhe a trilha de primeiros passos em `references/primeiros-passos.md` |

### 4. Entregue os quatro blocos

Nesta ordem, cada um em bloco de código separado para copiar sem editar.

**Bloco 1. Instruções do projeto.** Preencha o modelo de `references/instrucoes-modelo.md` sem mudar a estrutura. É o texto que vai no campo de instruções do projeto no claude.ai. Nome do projeto: o nome do cliente como a equipe o chama.

**Bloco 2. Briefing.** Arquivo `briefing-<cliente>.md` no formato de `../metodo-orbe/references/briefing-modelo.md`, com fatos, suposições marcadas e faltas marcadas. Se puder criar arquivo, crie e anexe. Se não puder, entregue em bloco de código.

**Bloco 3. O que subir no conhecimento do projeto.** Lista curta e marcada:

- [ ] `briefing-<cliente>.md` (o arquivo acima)
- [ ] Brandkit ou manual da marca, se existir
- [ ] Link do Instagram e dos outros canais
- [ ] Proposta ou escopo contratado
- [ ] Plano de anúncios com registro de leituras, quando houver tráfego
- [ ] Benchmark de anúncios do nicho, quando for feito
- [ ] Roteiro de atendimento ou playbook de SDR, quando houver

**Bloco 4. Primeiros passos.** O plano dos primeiros 30 dias na trilha escolhida, adaptado ao cliente: o que a Orbe faz, o que o cliente precisa entregar, a ordem e o prazo. Formato em `references/primeiros-passos.md`. Feche com a pauta da reunião de kickoff e com a lista de `[FALTA]` transformada em perguntas para essa reunião.

### 5. Feche com um próximo passo

Uma linha: a primeira tarefa a rodar dentro do projeto novo, com a skill que resolve. Quase sempre é `diagnostico-perfil`.

## Regras

- **Siga o molde.** O padrão das instruções é o que a Orbe já usa em todos os projetos. Só entram no modelo as variáveis do cliente e os blocos opcionais previstos.
- **Nada inventado.** Diferencial, número e prova só entram se a equipe informou ou se está visível no perfil. O resto vira `[FALTA]`.
- **Frase de missão específica.** "Ser a maior referência" pede complemento: em quê e onde. "Maior referência em harmonização facial em Goiânia" serve. "Maior referência do mercado" não serve.
- **Dado sensível fica fora das instruções.** Faturamento, contrato, problema societário e dado pessoal dos donos vão para o briefing só se forem necessários ao trabalho, e nunca para as instruções do projeto.
- **Cliente regulado nunca sai sem o bloco de regras.** Se o conselho não está em `nichos-regulados.md` ou está marcado como não conferido, escreva isso no plano e peça a norma ao cliente no kickoff.
- **Texto das instruções não passa pelo humanizer.** É instrução para o modelo, e o molde é fixo. Briefing e plano seguem `../metodo-orbe/references/escrita-humana.md`.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/perguntas.md` | Blocos A e B, com o porquê de cada pergunta |
| `references/instrucoes-modelo.md` | Os três moldes de instruções do projeto e os blocos opcionais |
| `references/primeiros-passos.md` | Trilhas de 30 dias por objetivo, pauta de kickoff e pedido de acessos |
