# Perguntas em caixa

> Verificado em 22/12/2026 · v1.2 · volatilidade: média

Regra da casa número 9. Vale para todas as skills deste plugin.

**Toda pergunta a quem ativou a skill abre em caixa de seleção.** Pergunta solta no meio do texto do chat não vale: a pessoa lê por cima, responde pela metade e a rodada se perde. Na caixa ela vê as opções, clica e segue.

A regra 2 continua de pé: pergunte só o que muda a entrega. Esta regra trata de como perguntar, e não de perguntar mais.

## A ferramenta

Use a ferramenta de perguntas com opções do ambiente. No Claude Code e no Cowork ela se chama `AskUserQuestion`. Em outro ambiente, use a equivalente (caixa de seleção, cartão de decisão, formulário de opções).

Limites da `AskUserQuestion`, conferidos na documentação da Anthropic em 07/12/2026:

| Campo | Limite |
|---|---|
| Perguntas por caixa | 1 a 4 |
| Opções por pergunta | 2 a 4, cada uma com rótulo curto e uma linha de descrição |
| Cabeçalho da pergunta | até 12 caracteres |
| Seleção múltipla | ligada pergunta a pergunta (`multiSelect`) |
| Resposta livre | a caixa já traz o campo "Outro"; não crie uma opção "Outro" |
| Subagente | a ferramenta não existe dentro de subagente; pergunte antes de delegar |

## Como montar a caixa

1. **Uma decisão por pergunta.** Se a frase tem "e" ligando duas decisões, são duas perguntas.
2. **Rótulo com a palavra de quem responde.** "Só a vitrine", e não "Auditoria parcial de presença".
3. **Descrição diz o que acontece se a pessoa escolher.** "Audita o Instagram e o Google agora; o resto fica para a semana 1."
4. **A recomendada vai primeiro**, com "(recomendado)" no fim do rótulo. Só recomende quando houver motivo, e o motivo vai na descrição.
5. **Seleção múltipla quando mais de uma resposta cabe.** Serviços contratados, canais de venda, anexos.
6. **Mais de quatro opções:** junte as vizinhas em uma ("Lançamento ou promoção") ou divida em duas perguntas na mesma caixa. Nunca corte uma opção real para caber.
7. **Mais de quatro perguntas:** caixas seguidas, da que mais muda a entrega para a que menos muda. Depois de cada caixa, aproveite as respostas para pular o que ficou respondido.
8. **Pedido de material vai junto da primeira caixa**, em uma linha de texto: arquivos, links e prints não cabem em opção.

## Pergunta de resposta aberta

Nome, mensagem principal, carro-chefe, tom de voz. A caixa abre do mesmo jeito, com o que você já sabe virando opção.

- **Com material para deduzir:** as opções são o que você deduziu, até três, e a pessoa confirma com um clique ou corrige em "Outro". É a caixa de conferência: "Carro-chefe: harmonização facial. Confere?"
- **Sem material:** ofereça as respostas mais comuns naquele nicho e "Não sei ainda", que vira `[FALTA: ...]`. A resposta certa entra por "Outro".
- **Nunca abra caixa com opção de enfeite.** Se você não consegue escrever duas opções que alguém escolheria de verdade, a pergunta é um pedido de material e vai na linha de texto do item 8 acima.

## Aprovação também é pergunta

Seguir com a direção, gerar a imagem, aplicar o diff, escolher entre A, B e C, manter ou refazer a marca: tudo isso abre em caixa. Parar e escrever "posso seguir?" no chat é a mesma falha.

Sem resposta, vale o que a skill definir como padrão. Silêncio nunca aprova ação que gera custo, publica, envia ou altera conta de cliente.

## Quando a ferramenta não existe

Alguns ambientes não têm caixa (projeto de cliente aberto no chat comum, por exemplo). Aí, e só aí, a pergunta vai em texto, no formato mais parecido com a caixa:

- uma mensagem só, perguntas numeradas;
- opções com letra em cada pergunta (a, b, c), a recomendada marcada;
- peça a resposta no formato "1b, 2a e c, 3: texto livre".

Não misture a pergunta com a entrega. A mensagem de perguntas tem só as perguntas.

## Caixas fixas de cada skill

O cabeçalho já está dentro dos 12 caracteres. "(vários)" indica seleção múltipla. Pule a pergunta que o pedido, o briefing ou o brandkit já respondem.

### Entrada de cliente (`../../novo-cliente/SKILL.md`)

**Caixa 1, abertura. Vai sempre**, com o pedido de material em uma linha.

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Contratado | O que foi contratado? (vários) | Social orgânico · Tráfego pago · Site ou landing page · SEO e Google |
| Mais frentes | Mais alguma frente no contrato? (vários) | WhatsApp e atendimento · Marca e identidade · Vídeo · Nenhuma dessas |
| Auditoria | Quer a auditoria já agora? | Completa: vitrine, conteúdo, mercado, concorrentes e as frentes contratadas · Só a vitrine: Instagram e Perfil da Empresa no Google · Agendar para a semana 1 |

**Caixa 2, essenciais de escolha.**

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Tipo | O cliente é o quê? | Marca ou empresa · Profissional com nome próprio · A própria agência ou empresa do grupo |
| Como compra | Como o cliente final compra? (vários) | WhatsApp · Agendamento · Site ou loja online · Loja física ou visita |
| Objetivo | Qual o objetivo dos próximos 90 dias? | Encher a agenda de serviço local · Vender mais no e-commerce · Gerar lead de alto valor · Autoridade do profissional |
| Regulado | É profissão ou produto regulado? | Não · Saúde (CFM, CFO, CFBM) · Advocacia (OAB) · Imóveis, crédito ou Anvisa |

**Caixa 3, conferência.** O que você deduziu do material, para confirmar ou corrigir em "Outro": nome do cliente, o que vende e carro-chefe, sede e abrangência, em que quer ser a maior referência. Número da meta e registro no conselho entram aqui quando faltarem.

**Caixa 4, complementares.** No máximo uma caixa, com as quatro perguntas do Bloco B que mais mudam o plano e ainda estão sem resposta. O resto vira `[FALTA: ...]` e pergunta para o kickoff.

**Marca.** As caixas "Material" e "Cores" do brand kit, abaixo, entram logo depois da abertura.

**Engine.** Depois da auditoria, para o responsável da conta definir o que rege o trabalho.

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Objetivo | Qual objetivo rege os próximos 90 dias? | Até três propostas tiradas do briefing e da auditoria, cada uma com número, prazo e o motivo na descrição |
| Métrica | Que número mostra que deu certo? | Os dois ou três que o cliente consegue medir hoje |

Sem resposta, a engine sai com `[FALTA: objetivo]`. Silêncio não define objetivo.

### Auditoria do cliente (`../../auditoria-cliente/SKILL.md`)

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Alcance | O que entra na auditoria? | Completa (recomendado): vitrine, conteúdo, mercado, concorrentes e plano · Só a vitrine · Só o mercado e os concorrentes |
| Instagram | Como eu olho o Instagram? | Pelo seu navegador (recomendado): abro abas novas, só leio, não curto nem sigo · Vou mandar prints · Só o que for público: foto, destaques e melhores posts ficam sem avaliar |
| Concorrentes | Com quem comparar? | Os do briefing, pelo nome · Os que eu encontrar na praça, mostro antes de seguir · Vou mandar a lista |
| Anúncios | Posso ler a conta de anúncios, sem alterar nada? | Pode ler · Não, usar só a Biblioteca de Anúncios |

A última só aparece quando há conector de Meta com a conta do cliente. Ela separa o que o perfil alcança sozinho do que foi comprado.

### Arte (`../../arte/SKILL.md`)

**Caixa 1, a peça.**

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Objetivo | Para que serve a peça? | Autoridade ou branding · Conversão · Lançamento ou promoção · Alcance |
| Onde roda | Onde vai rodar? (vários) | Feed ou carrossel · Capa de Reels · Stories · Anúncio |
| Formato | Qual formato? | 4:5 · 9:16 · 1:1 · 16:9 |
| Quantidade | Peça única ou série? | Peça única · Série de 3 a 5 · Série maior |

**Caixa 2, a mensagem e a marca.**

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Mensagem | Qual a mensagem principal, em até 8 palavras? | As frases que o pedido já trouxe · Proponha três para eu escolher |
| Percepção | Que percepção a peça deve passar? | Os adjetivos do brandkit · Três conjuntos de adjetivos que cabem ao pedido |
| Marca | De onde vêm cor, fonte e tom? | Brandkit do projeto · Vou mandar cores e fontes · Pode propor uma paleta |
| Regulado | Setor regulado? | Não · Saúde · Financeiro · Outro regulado |

**Caixa 3, o acabamento.**

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Texto | O texto entra na imagem? | Arte-base, sem texto e sem logo · Headline curta dentro da imagem |
| Logo | Como a logo entra? | Modo seguro (recomendado): zona limpa, você aplica o original · Fidelidade máxima: o gerador copia a PNG e eu confiro |
| Anexos | O que você vai anexar? (vários) | Logo em PNG · Foto da pessoa · Foto do produto · Referência visual |
| Não quero | O que não pode aparecer? | O que o brandkit já veta · Nada além do brandkit |

O que não pode mudar em cada anexo segue a trava de fidelidade: nada muda, salvo o que a pessoa listar em "Outro".

**Caixa 4, a direção.** Depois de apresentar as três: cabeçalho "Direção", opções A, B e C, com o conceito de cada uma em uma linha na descrição.

### Brand kit (`../../brand-kit/SKILL.md`)

**Caixa 1, material.** Vai na entrada, com o pedido da logo em uma linha de texto: "Anexe a logo no melhor arquivo que tiver".

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Material | O que mais existe da marca? (vários) | Manual ou brandbook · Pasta no Drive: mando o link · Documentos, apresentações ou peças aprovadas · Só a logo |
| Fontes | Quais fontes a marca usa? | Tenho os arquivos · Sei o nome · Não sei: identificar pelo material |

**Caixa 2, cores.** Depois da extração, com a prancha já mostrada. Cada opção leva nome comum e HEX.

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Cores | Quais são as cores principais? | O conjunto que o script sugeriu, com a origem (recomendado) · Um segundo conjunto, se a medição deixou dúvida · Vou mandar os códigos |
| Dominante | Qual cor manda nas peças? | Cada uma das principais, até quatro |

**Caixa 3, escopo.** Quando o pedido não diz.

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Modo | O que você precisa agora? | Regras da marca: o arquivo que as skills leem · Kit completo: manual em PDF e arquivos de logo |
| Caminho | O que fazer com a identidade atual? | Manter · Refinar os pontos identificados · Rebranding completo |

Na segunda, a recomendada vai primeiro e a descrição traz o impacto de cada caminho. Sem resposta, nada de logo, paleta ou tipografia muda.

### Sem cara de IA (`../../sem-cara-de-ia/SKILL.md`)

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Direção | Sigo com esta direção? | Seguir · Ajustar a direção · Só polimento, sem mudar a direção |
| Imagem | Gero a imagem da abertura? | Gerar com este prompt · Ajustar o prompt · Não gerar |

A primeira vem depois da auditoria e das cinco linhas da direção. A segunda só aparece quando há ferramenta de imagem, com prompt, modelo e tamanho já mostrados.

### Montar arte (`../../montar-arte/SKILL.md`)

| Cabeçalho | Pergunta | Opções |
|---|---|---|
| Ferramenta | Onde você quer fechar esta arte? | Direto em PNG (recomendado): o mais rápido, igual em todo computador · Photoshop: PSD em camadas por script · PhotoCraft: arquivo em camadas, sem assinatura · Canva ou Figma: design editável na conta |
| Instalar | Posso instalar o PhotoCraft neste computador? | Instalar · Agora não, seguir direto em PNG |

Só entram na primeira as opções que o computador da pessoa tem. A escolha fica guardada e não é perguntada de novo a cada peça. A segunda só aparece se a pessoa escolheu PhotoCraft e ele não está instalado.

### As outras skills

| Skill | Quando pergunta | Cabeçalho e opções |
|---|---|---|
| Todas | O material pode ser apresentado e também impresso | "Formato": HTML para apresentar (recomendado) · PDF · Os dois |
| Diagnóstico de perfil | O pedido não diz o que revisar | "O que olhar" (vários): Instagram · Perfil da Empresa no Google · Link da bio e destino · Tudo |
| Estratégia de conteúdo | Falta o tamanho do plano | "Horizonte": 30 dias · 90 dias. "Ritmo": o que o contrato diz · o que o cliente consegue gravar hoje |
| Criar conteúdo | Falta formato ou tipo | "Formato": Reels · Carrossel · Stories · Legenda. "Tipo": Conexão · Objeção · Autoridade · Crescimento |
| Copy | Falta dizer qual peça | "Peça": Página ou landing page · Bio e perfil · Roteiro de WhatsApp · E-mail |
| Criativos de anúncio | Falta objetivo ou volume | "Objetivo": Mensagem no WhatsApp · Lead · Venda no site · Alcance. "Quantidade": 3 ângulos · 6 ângulos · 10 ou mais |
| SEO | Falta a frente | "Frente": Mapa e Perfil da Empresa · Página de serviço · Conteúdo e blog · Resposta de IA |
| CRO | Falta o que a página deve fazer | "Meta": Chamar no WhatsApp · Agendar · Comprar · Deixar contato |
| Inteligência de mercado | Falta a decisão que a pesquisa apoia | "Decisão": Conteúdo e criativos do trimestre (recomendado) · Entrar em praça ou nicho novo · Preço e oferta · Responder a um concorrente |
| Design de documentos | Falta formato ou saída | "Documento": Proposta · Relatório · Apresentação · E-book ou guia. "Saída": HTML para apresentar · PDF para imprimir ou enviar · PNG por página |
| Atualizar marketing | Antes de aplicar o que a rotina propôs | "Aplicar": Tudo · Só os arquivos que eu marcar · Nada, só o relatório |

Skill que já tem a resposta no pedido não abre caixa. A tabela diz como perguntar quando precisar, e não que toda skill começa perguntando.

## Checagem

- [ ] Nenhuma pergunta ficou solta no texto da resposta
- [ ] Cada caixa tem de 1 a 4 perguntas e cada pergunta de 2 a 4 opções
- [ ] Cabeçalhos com até 12 caracteres
- [ ] A recomendada está em primeiro e diz por quê
- [ ] O que o material já respondia não foi perguntado de novo
- [ ] Aprovação que gera custo ou mexe em conta passou por caixa, e silêncio não contou como sim
