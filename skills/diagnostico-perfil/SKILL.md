---
name: diagnostico-perfil
description: "Revisão rápida da vitrine do cliente, o Pilar 1 do Framework Orbe. Use quando pedirem para revisar bio, nome, foto, destaques, fixados, link da bio ou feed, avaliar o Perfil da Empresa no Google, conferir se as correções da auditoria foram aplicadas, atualizar a linha de base ou entender por que o perfil recebe visita e não converte. Também atende 'o que melhorar na bio', 'revisa meu perfil' e /diagnostico-perfil. Para auditoria de entrada ou material de apresentação, com concorrentes, melhores posts, gráficos e a marca do cliente em HTML, use auditoria-cliente."
license: MIT
metadata:
  version: "1.2.0"
---

# Diagnóstico de perfil

Antes de produzir conteúdo, arrume o que o visitante vê quando chega. Conteúdo bom jogado em vitrine ruim perde o cliente na porta. Este é o Pilar 1 do Framework Orbe.

**Esta skill ou a `auditoria-cliente`?** Cliente novo, reunião de apresentação ou pedido de "auditoria": `auditoria-cliente`, que olha também o mercado, os concorrentes e as melhores peças, e entrega em HTML. Ponto específico do perfil, conferência depois da correção ou resposta rápida para a equipe: esta aqui. Na dúvida, faça a auditoria.

Leia antes: `../metodo-orbe/SKILL.md` e o briefing do cliente. Para o estado atual das plataformas, `../metodo-orbe/references/estado-do-mercado.md`.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## O que você precisa

- O @ do perfil. Se houver ferramenta de navegação, abra e leia o perfil. Se não houver, peça capturas de tela do topo do perfil, dos destaques, dos três fixados, das nove últimas publicações e do Insights dos últimos 30 dias.
- O link da bio aberto.
- O Perfil da Empresa no Google, se o cliente atende em endereço físico ou região.
- O objetivo do cliente (do briefing).

Sem acesso ao perfil e sem capturas, diga que o diagnóstico depende disso e entregue o checklist para a equipe preencher. Não descreva um perfil que você não viu.

## O teste dos cinco segundos

Comece por aqui. Um desconhecido abre o perfil e, em cinco segundos, precisa responder:

1. O que essa marca ou pessoa faz?
2. Para quem?
3. Onde? (para negócio local)
4. Por que confiar?
5. Qual é o próximo passo?

Cada pergunta sem resposta é um achado de prioridade alta.

## Os dez pontos da vitrine

Avalie cada um com nota: **ok**, **ajustar** ou **refazer**. Sempre com a evidência (o que está lá hoje) e a correção pronta.

| # | Ponto | O que conferir |
|---|---|---|
| 1 | Nome de usuário | Fácil de falar, de digitar e de achar. Sem número e sublinhado à toa |
| 2 | Campo nome | É texto de busca dentro e fora do Instagram. Leva especialidade e cidade ("Dermatologista em Goiânia"), e não só o nome próprio |
| 3 | Foto | Rosto nítido para profissional, logo legível para marca. Reconhecível em tamanho de story |
| 4 | Bio | Quatro linhas: o que faz e para quem, prova ou diferencial com fato, local e área de atendimento, chamada para a ação. Registro profissional quando o conselho exige |
| 5 | Link e botões | Um destino principal. WhatsApp com mensagem pronta. Botão de ação configurado. Página de links com no máximo quatro opções, a primeira sendo a que vende |
| 6 | Destaques | Em ordem de decisão de compra: comece aqui ou quem somos, serviços ou produtos, resultados e depoimentos permitidos, como funciona, dúvidas, localização. Capas no padrão da marca. Nada vencido |
| 7 | Fixados | Os três trabalham juntos: um apresenta, um prova, um vende ou tira a principal objeção |
| 8 | Feed, primeira dobra | As nove últimas capas deixam claro o tema da conta? Capa legível em miniatura? Tem rosto? Tem variedade de formato? |
| 9 | Mistura de conteúdo | Classifique as últimas 12 a 20 publicações nos quatro tipos (Conexão, Objeção, Autoridade, Crescimento). Quase sempre falta Conexão e Objeção |
| 10 | Conformidade | Nicho regulado: identificação profissional, promessas, antes e depois, imagem de paciente. Ver `../metodo-orbe/references/nichos-regulados.md` |

## Fora do Instagram

- **Perfil da Empresa no Google** (negócio local): categoria principal correta, serviços listados, horário, fotos recentes, nota e volume de avaliações, respostas às avaliações, nome, endereço e telefone iguais aos do Instagram e do site. O detalhe está em `../seo/references/seo-local.md`.
- **Destino do link:** abre rápido no celular? Continua a promessa da bio? Tem um caminho claro para o WhatsApp ou para a compra? Se for página, passe pela skill `cro`.
- **WhatsApp Business:** foto, descrição, horário, catálogo, mensagem de saudação e tempo de primeira resposta.

## Linha de base

Registre os números de hoje para comparar em 30 e 90 dias. Só o que existe no Insights ou em fonte do cliente. O que faltar entra como `[FALTA: ...]`.

| Métrica | Hoje | Fonte | Data |
|---|---|---|---|
| Seguidores | | | |
| Contas alcançadas (30 dias), seguidores e não seguidores | | | |
| Visitas ao perfil (30 dias) | | | |
| Toques no link ou no botão de contato (30 dias) | | | |
| Conversas iniciadas no WhatsApp por semana | | | |
| Agendamentos ou vendas por semana | | | |
| Nota e número de avaliações no Google | | | |
| Melhores três publicações por envio e por salvamento | | | |

Taxa que interessa: visitas ao perfil que viram toque no link. Se muita gente visita e pouca toca, o problema é a vitrine. Se pouca gente visita, o problema é o conteúdo ou a distribuição.

## Entrega

Resposta para a equipe sai no chat, no formato abaixo. Se o material vai para o cliente, monte pela `auditoria-cliente` com o alcance "só a vitrine", que traz o perfil de hoje ao lado do ideal, em HTML. Os critérios do perfil ideal, com exemplo de capa de destaque e de fixado, estão em `../auditoria-cliente/references/vitrine-ideal.md`.

```markdown
# Diagnóstico de perfil · <CLIENTE> · <data>

## Leitura rápida
<até cinco linhas: o que o perfil comunica hoje e onde perde o visitante>

## Teste dos cinco segundos
<as cinco perguntas, com passa ou não passa>

## Achados por prioridade
| # | Ponto | Hoje | Problema | Correção |
|---|---|---|---|---|
(alta primeiro; cada correção pronta para aplicar)

## Textos prontos
- Campo nome: ...
- Bio (versão recomendada e uma alternativa): ...
- Mensagem pronta do WhatsApp: ...
- Destaques, na ordem, com o que vai em cada um: ...
- Fixados sugeridos: ...

## Linha de base
<tabela>

## Próximo passo
<um só>
```

## Regras

- Correção sempre pronta. "Melhorar a bio" não é entrega. A bio reescrita é.
- Bio em linguagem de cliente, sem jargão do setor e sem adjetivo vazio. Siga `../metodo-orbe/references/escrita-humana.md`.
- Mudança no perfil do cliente só é aplicada com aprovação. O diagnóstico propõe.
- Não invente número de mercado para justificar um achado. O argumento é o teste dos cinco segundos e o dado da própria conta.
- Se o achado principal for de oferta ou posicionamento e não de perfil, diga isso primeiro.

## Próximo passo habitual

Vitrine aprovada e aplicada, siga para `estrategia-conteudo` para montar a linha editorial.
