# Briefing do cliente (modelo)

> Verificado em 22/12/2026 · v1.1 · volatilidade: baixa

O briefing é o arquivo que todo projeto de cliente tem no conhecimento do projeto. Todas as skills leem dele antes de trabalhar. Quem preenche é a skill `novo-cliente`, a partir das respostas da equipe. Quem atualiza é qualquer skill que descobrir um fato novo, sempre com data.

Regras de preenchimento:

- Fato confirmado entra sem marca. Suposição entra como `[SUPOSIÇÃO: ...]`. Dado que falta entra como `[FALTA: ...]`.
- Frase do cliente entra entre aspas, do jeito que ele falou. É a matéria-prima de copy mais valiosa do arquivo.
- Nada de adjetivo sem fato. "Atendimento diferenciado" não é informação. "Responde no WhatsApp em até 10 minutos, das 8h às 20h" é.
- Nome do arquivo: `briefing-<cliente>.md`.

Copie o bloco abaixo e preencha.

```markdown
# Briefing · <NOME DO CLIENTE>

Atualizado em: <DD/MM/AAAA> · Responsável na Orbe: <nome>

## 1. Negócio
- O que vende, em uma frase:
- Tipo: <marca | profissional | loja | e-commerce | indústria | serviço>
- Nicho e especialidade:
- Sede e área de atendimento: <cidade, bairros, região, Brasil>
- Tempo de mercado:
- Regulado? <não | CFM | CFO | CFBM | OAB | Creci | outro> · Registro: <CRM/RQE, CRO, OAB, Creci>
- Donos e quem aparece em vídeo:

## 2. Oferta
- Carro-chefe (o que mais vende ou mais dá margem):
- Outros serviços ou linhas, em ordem de prioridade:
- Tíquete médio e faixa de preço:
- Como o cliente final compra: <WhatsApp | site | loja física | agendamento | visita>
- Capacidade: <quantos atendimentos ou pedidos a mais cabem por mês>
- Sazonalidade e datas fortes:

## 3. Cliente ideal
- Quem é (idade, momento de vida, bairro ou cidade, renda aproximada):
- O que ele quer resolver, nas palavras dele:
- O que quase o impede de comprar (objeções reais ouvidas):
- Como ele descobre e compara (Instagram, Google, indicação, mapa):
- Quem a marca não quer atender:

## 4. Posicionamento
- Por que escolhem este cliente e não o concorrente (com fato):
- Provas disponíveis: <avaliações, números, casos, prêmios, formação>
- Tom de voz: <três palavras e um exemplo de frase que soa como a marca>
- O que a marca nunca diz ou faz:
- Brandkit: <`brandkit-<cliente>.md`, feito pela skill `brand-kit`, e o manual original se existir>

## 5. Concorrência
- Três concorrentes diretos (nome, @, cidade):
- Referências que os donos admiram (nome, @, o que admiram):
- O que os donos não querem parecer:

## 6. Presença atual
- Instagram: <@, seguidores, frequência atual>
- Outros canais: <TikTok, YouTube, site, blog, Perfil da Empresa no Google, WhatsApp Business>
- Tráfego pago: <roda ou não, verba mensal, quem gerencia, conta de anúncios>
- O que já funcionou (com dado, se houver):
- O que já deu errado:

## 7. Objetivo e medida
- O que o cliente disse que quer, com número (o objetivo que rege o trabalho fica na `engine-<cliente>.md`):
- Como vamos medir: <agendamentos, vendas, leads qualificados, faturamento>
- Número de partida (linha de base) e data:
- Verba de mídia aprovada:

## 8. Operação
- Quem aprova as peças e em quanto tempo:
- Quem grava, onde e com que frequência:
- Quem atende o WhatsApp e em que horário:
- Entregas contratadas por mês: <quantidade por formato>
- Acessos que a Orbe tem: <Instagram, Meta Ads, Google, site>

## 9. Restrições
- Temas proibidos pelo cliente:
- Restrições legais ou do conselho já conhecidas:
- Autorizações de imagem: <quem pode aparecer>

## 10. Frases do cliente
> "<frase literal dita pelo dono ou por cliente final>"

## 11. Registro de decisões
| Data | Decisão | Motivo |
|---|---|---|
```

## O mínimo para começar

Se a equipe tiver pouco tempo, estes oito itens bastam para as skills trabalharem. O resto entra como `[FALTA]` e vira pergunta para a próxima reunião.

1. O que vende e para quem.
2. Cidade ou área de atendimento.
3. Carro-chefe e faixa de preço.
4. Como o cliente final compra.
5. Objetivo de 90 dias com número.
6. Três concorrentes ou referências.
7. Tom de voz em três palavras.
8. Se é nicho regulado e qual o registro.
