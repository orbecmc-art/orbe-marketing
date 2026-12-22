---
name: auditoria-cliente
description: "Auditoria completa do cliente, entregue em HTML com a identidade visual dele, gráficos e perfil de hoje ao lado do ideal. Use na entrada de um cliente, antes de apresentar estratégia, ou quando pedirem 'auditoria', 'auditoria do Instagram', 'análise completa do perfil', 'análise de mercado e concorrentes para apresentar', 'o que está funcionando lá fora' ou /auditoria-cliente. Cobre conta, vitrine (nome, foto, bio, link, destaques com capa, fixados, feed), melhores posts, tipo de negócio, concorrentes com o que dá certo e o que não dá, peças de fora que valem adaptar, anúncios, voz do cliente, funil, ideias e plano de 90 dias. Abaixo do piso de profundidade, não monta."
license: MIT
metadata:
  version: "1.0.0"
---

# Auditoria do cliente

Esta é a primeira entrega que o cliente vê da Orbe. Ela precisa provar que a agência entendeu o negócio, o mercado e o perfil dele melhor do que qualquer concorrente entendeu. O resultado é uma página em HTML com a marca do cliente, feita para ser aberta na reunião e percorrida com ele.

Leia antes: `../metodo-orbe/SKILL.md`, o `briefing-<cliente>.md`, o `brandkit-<cliente>.md` e a `engine-<cliente>.md`, se já existirem.

**Pergunta abre em caixa.** O que esta skill precisar perguntar ou pedir para aprovar sai pela ferramenta de perguntas com opções, e não em texto no chat. Regra e caixas desta skill em `../metodo-orbe/references/perguntas-em-caixa.md`.

## O que separa esta auditoria de uma superficial

| Superficial | Esta |
|---|---|
| "A bio pode melhorar" | A bio reescrita, no limite de caracteres, com a razão de cada linha |
| "Concorrente X é forte no Reels" | O que X fez, em qual peça, com que resultado, e o que o cliente leva daí |
| Lista de concorrentes com seguidores | Acertos e erros de cada um, com evidência, e o espaço que ninguém ocupa |
| "Poste mais bastidor" | Peça que passou do normal da conta, por que segurou a atenção e a versão do cliente |
| "O vídeo de 80 mil foi um sucesso" | Quanto daquele número foi anúncio e quanto o vídeo rende sozinho |
| Média de mercado sem fonte | A mediana da própria conta e quantas vezes cada peça passou dela |
| Texto corrido em .md | Página com a marca do cliente, gráfico, perfil de hoje e perfil ideal |

## Fluxo

### 1. Marca primeiro

A página veste a marca do cliente, então as cores precisam estar certas antes. Se não existe `brandkit-<cliente>.md` com as cores principais confirmadas, rode `brand-kit` pela seção "Entrada da marca": logo, extração, caixa de confirmação. Sem a logo, siga com as cores que o site e o perfil mostram, marque como `[SUPOSIÇÃO]` e peça a confirmação antes de apresentar.

### 2. Combine o acesso e o alcance

Uma caixa só, com o que o pedido não respondeu (caixas prontas em `../metodo-orbe/references/perguntas-em-caixa.md`):

- **Alcance:** completa (padrão), só a vitrine ou só o mercado.
- **Como olhar o Instagram:** pelo navegador da pessoa (recomendado), por prints ou só com o que é público. O Instagram não abre por busca nem por leitura de página: sem navegador e sem prints, foto, destaques, fixados e melhores posts **não podem ser avaliados**, e a pessoa precisa saber disso antes.
- **Concorrentes:** os do briefing, para confirmar ou trocar.

### 3. Colete

Siga `references/roteiro-da-coleta.md`: o que abrir, em que ordem, o que anotar e a amostra mínima. Salve os prints e as anotações enquanto coleta. Tudo o que entrar na página tem link ou print, e data.

### 4. Analise

- Vitrine, ponto a ponto, com o ideal pronto: `references/vitrine-ideal.md`.
- Tipo de negócio, concorrentes, peças de dentro e de fora: `references/mercado-e-conteudo.md`.
- Alcance próprio separado da verba, quando houver acesso à conta de anúncios: passo 3 do roteiro.
- Anúncios, voz do cliente e demanda: módulos 2, 4 e 5 de `../inteligencia-mercado/SKILL.md`.
- Nicho regulado: `../metodo-orbe/references/nichos-regulados.md`. Concorrente que fere a regra do conselho não vira referência, por mais que renda.

Feche a análise escrevendo três coisas antes de montar: a **tese** (uma frase que o cliente repetiria para o sócio), o que **não mexer** e a **uma coisa** que muda mais resultado com menos esforço.

### 5. Monte a página

1. Copie `assets/exemplo-auditoria.json` para a pasta do cliente como `auditoria-<cliente>.json` e troque tudo. O exemplo é fictício: nenhum texto, número ou nome dele pode sobrar. Apague a linha `demonstracao`.
2. Preencha `tema` com as cores e fontes do brandkit. Se a fonte da marca não está em `../design-documentos/assets/fontes`, informe os arquivos em `tema.arquivos_fonte`.
3. Ponha a logo original em `tema.logo_escuro` (versão que lê sobre fundo escuro) ou `tema.logo_claro` (a que lê sobre fundo claro), conforme `tema.capa`, e os prints ou capas em `imagem`, nos campos que aceitam imagem.
4. Confira a profundidade e monte:

```bash
python3 <skill>/scripts/montar_auditoria.py auditoria-cliente.json --conferir
python3 <skill>/scripts/montar_auditoria.py auditoria-cliente.json -o auditoria-cliente.html
```

O script não monta abaixo do piso. Falta de dado se resolve coletando, e não baixando o piso nem inventando. Quando a coleta não puder terminar (cliente ainda não mandou print, perfil fechado), use `--rascunho`: a página sai com a faixa "Rascunho interno" e não vai para o cliente.

5. Escreva os textos por `../metodo-orbe/references/escrita-humana.md`, com a `humanizer` por último quando estiver instalada.

### 6. Olhe antes de entregar

Abra a página no computador (1280 px) e no celular (390 px) e percorra até o fim. Confira a logo no fundo certo, gráfico com número igual ao do texto, capas de destaque legíveis pequenas, link que abre, nada cortado. Passe o checklist de `../design-documentos/references/qa-visual.md` e a frente de tela de `../metodo-orbe/references/vicios-de-ia.md`.

### 7. Entregue

- **O HTML**, um arquivo só, com fontes e imagens dentro. Abre sem internet.
- **PDF só se pedirem**, para imprimir ou mandar no WhatsApp: `../design-documentos/scripts/html_para_pdf.py`. Regra completa em `../metodo-orbe/references/formatos-de-entrega.md`.
- **A engine atualizada:** os achados que viram decisão entram na `engine-<cliente>.md`, na seção de achados da auditoria, em .md, porque ali quem lê são as skills. Modelo em `../novo-cliente/references/engine-modelo.md`.
- **No chat, até seis linhas:** a tese, a uma coisa, o que ficou sem verificar e o próximo passo. A análise não se repete no chat.

## O piso de profundidade

O script reprova o que estiver abaixo disto na auditoria completa:

| Parte | Piso |
|---|---|
| Vitrine | Os oito pontos (usuário, nome, foto, bio, link, destaques, fixados, feed), cada um com hoje, mercado, ideal e situação |
| Perfil ideal | Bio de 3 a 5 linhas em até 150 caracteres, campo nome, 4 ou mais destaques com capa, 3 fixados com papel |
| Conteúdo do cliente | 12 publicações medidas e classificadas nos quatro tipos. O ideal é 30 |
| Concorrentes | 5, com ao menos uma referência de fora da praça. Cada um com 2 acertos, 1 erro, evidência e o que trazer |
| Matriz | 6 critérios comparados, cliente incluído |
| De fora | 5 peças que deram certo em outros perfis, com link, resultado, por que funciona e a versão do cliente |
| Resumo | 3 forças e 3 travas |
| Plano | 30, 60 e 90 dias |
| Método | De onde veio cada dado, e o que não foi verificado |

Piso é o mínimo para existir. Número inventado para passar no piso é falha mais grave do que auditoria incompleta.

## Regras

- **Só leitura.** Não curta, não siga, não comente e não mude nada em perfil, site ou conta.
- **Só o que foi visto.** Ponto sem print nem acesso sai como "Não verificado", com o que falta para verificar.
- **Tudo tem veredito.** Positivo, ajustar ou refazer. O que está bom é dito com a mesma clareza do que está ruim: o cliente precisa saber no que não mexer.
- **Correção pronta para aplicar.** Cada "refazer" vem com a versão nova escrita.
- **Desconte a verba antes de elogiar.** Com a conta do cliente conectada, recorde só é recorde depois de tirar o anúncio. Em concorrente isso não dá para ver, então o alcance dele é indício.
- **Compare com a própria conta.** Mediana, e quantas vezes a peça passou dela.
- **Concorrente com fato, sem deboche.** A página pode circular.
- **Nada muda no perfil sem aprovação.** A auditoria propõe.
- **Um cliente não aparece no outro.** Nem dado, nem marca, nem frase.

## Referências

| Arquivo | Conteúdo |
|---|---|
| `references/roteiro-da-coleta.md` | O que abrir, em que ordem, amostra mínima, o que anotar e o que fazer sem acesso |
| `references/vitrine-ideal.md` | Critério de cada ponto do perfil e como montar a versão ideal: nome, foto, bio, link, destaques e capas, fixados e feed |
| `references/mercado-e-conteudo.md` | Leitura por tipo de negócio, acertos e erros de concorrente, desvio da média, peças de fora e versão do cliente |
| `assets/exemplo-auditoria.json` | Exemplo completo e fictício. É também o modelo do JSON |
| `assets/auditoria.css` e `assets/auditoria.js` | Visual e interação da página |
| `scripts/montar_auditoria.py` | Confere a profundidade e monta o HTML |

## Próximo passo habitual

Auditoria apresentada e vitrine aprovada, siga para `estrategia-conteudo`, que parte das ideias e da mistura recomendada aqui.
