# Busca por IA

> Verificado em 07/12/2026 · v1.0 · volatilidade: alta (motores, índices e rastreadores mudam em meses; rodar `atualizar-marketing`)

Como fazer o cliente ser citado quando alguém pergunta a um assistente de IA ou recebe um resumo de IA no Google. Os números que justificam a prioridade estão em `../../metodo-orbe/references/estado-do-mercado.md`.

## Como funciona, em resumo

O assistente recebe a pergunta, desdobra em várias buscas menores, consulta um índice (o do Google, o do Bing, o do Brave ou um próprio), lê trechos das páginas encontradas e monta a resposta citando algumas. Três consequências:

1. Quem não está bem na busca tradicional raramente é citado. SEO continua sendo a base.
2. A unidade citada é o trecho, e não a página. Trecho que faz sentido sozinho é mais citado.
3. Para recomendação ("melhor clínica de X em Goiânia"), o assistente se apoia no que terceiros dizem: avaliações, listas, matérias, diretórios.

Posição oficial do Google: não há marcação especial para aparecer em recursos de IA, e valem as mesmas boas práticas de conteúdo útil para pessoas. Não crie conteúdo fatiado para a máquina.

## Diagnóstico

### 1. Pergunte aos assistentes
Monte de 10 a 15 perguntas reais do público, em três grupos:

- Recomendação: "qual a melhor clínica de <serviço> em <cidade>?", "onde fazer <serviço> em <bairro>?"
- Decisão: "<opção A> ou <opção B>?", "quanto custa <serviço> em <cidade>?"
- Informação: "como funciona <serviço>?", "<serviço> dói?"

Faça cada uma no ChatGPT, no Gemini, no Perplexity e na busca do Google (resumo de IA e Modo IA, quando disponíveis). Registre:

| Pergunta | Motor | Cliente citado? | Quem foi citado | Fontes usadas | Informação errada sobre o cliente? |
|---|---|---|---|---|---|

Respostas variam a cada consulta. Repita as principais e trate o resultado como amostra.

### 2. Leia as fontes citadas
De onde o assistente tirou a resposta? Diretório, portal do setor, matéria, avaliação, site do concorrente? Essas fontes são o mapa de onde o cliente precisa estar.

### 3. Confira as páginas do cliente

| Checagem | Passa? |
|---|---|
| A primeira frase responde direto à pergunta da página? | |
| Cada resposta faz sentido fora do contexto? | |
| Há autor com nome, formação e registro? | |
| Dados e afirmações têm fonte? | |
| Há tabela de comparação onde a busca é "isto ou aquilo"? | |
| Há perguntas frequentes em linguagem natural? | |
| Os dados estruturados correspondem ao que está visível? | |
| A página foi revisada nos últimos seis meses, com data? | |
| O conteúdo aparece no HTML sem depender de script? | |
| O robots.txt permite os rastreadores de busca de IA? | |

### 4. Acesso dos rastreadores
Cada empresa tem rastreadores com funções diferentes: descoberta para busca (por exemplo, OAI-SearchBot, PerplexityBot, Claude-SearchBot), acesso a pedido do usuário (ChatGPT-User, Claude-User, Perplexity-User) e treinamento de modelo (GPTBot, ClaudeBot, Google-Extended). Bloquear os de treinamento é decisão do cliente. Bloquear os de busca tira o site das respostas.

Padrão recomendado: uma regra geral que permite o acesso, e exceções nomeadas só quando houver decisão consciente. Os nomes mudam; confira na documentação de cada empresa antes de editar o robots.txt. Verifique também se o site está no Bing (Bing Webmaster Tools), já que parte dos assistentes usa esse índice.

## Os três pilares

### Estrutura: conteúdo fácil de extrair

- Resposta em duas ou três frases logo depois do título ou do subtítulo.
- Subtítulos em forma de pergunta, como a pessoa pergunta.
- Um assunto por seção, com parágrafos curtos.
- Tabelas para comparação, listas para etapas.
- Definições claras ("X é...").
- Página de dúvidas por serviço.
- Dados estruturados coerentes com o que está na página.

### Autoridade: conteúdo que merece ser citado

- Informação de primeira mão: o que o profissional vê na prática, faixas de preço praticadas (quando permitido), prazos reais, erros comuns.
- Dado com fonte e data. O estudo de Princeton sobre o tema aponta que citações, estatísticas e referências aumentam a chance de aparecer, e que repetição de palavra-chave reduz.
- Autor identificado com credencial verificável.
- Página "sobre" e página de contato completas.
- Conteúdo datado e revisado.

### Presença: estar onde a IA procura

- Perfil da Empresa no Google completo e com avaliações recentes com texto. Ver `seo-local.md`.
- Nome, endereço e telefone idênticos em todo lugar.
- Perfis e listagens nos diretórios e portais que os assistentes citaram no diagnóstico.
- Menções em imprensa local e do setor.
- Listas de "melhores" publicadas por terceiros sérios. Lista feita pelo próprio cliente se colocando em primeiro lugar convence pouco e pode ser tratada como spam.
- YouTube: vídeos com título em forma de pergunta e descrição completa são fonte frequente.
- Marca descrita do mesmo jeito em todos os lugares: a mesma frase de o que faz, para quem e onde.

## O que mais é citado

- Páginas de comparação honestas.
- Guias com passo a passo.
- Perguntas frequentes bem respondidas.
- Dados próprios (pesquisa, levantamento, números do atendimento sem identificar ninguém).
- Páginas de preço claras, quando o nicho permite.
- Avaliações em plataformas de terceiros.

## Saúde, direito e finanças

Assistentes tendem a ser mais cautelosos e a preferir fonte institucional nesses temas. Para o cliente aparecer: autor com registro profissional visível, referência a norma e diretriz oficial, linguagem sem promessa, data de revisão. A regra do conselho vale para o site igual vale para o anúncio.

## O que não fazer

- Texto escondido ou instrução para a IA dentro da página.
- Página fatiada em blocos artificiais só para a máquina.
- Avaliação falsa e lista de "melhores" fraudada.
- Conteúdo em massa gerado sem revisão e sem experiência própria.
- Bloquear os rastreadores de busca sem saber.
- Prometer ao cliente posição em resposta de IA. Ninguém controla isso.

## Arquivo llms.txt

É uma proposta de arquivo que resume o site para modelos de linguagem. Não é padrão adotado oficialmente pelos grandes buscadores. Custa pouco fazer em site pequeno e não substitui nada acima. Trate como opcional e diga isso ao cliente.

## Acompanhamento

Mensal, com as mesmas perguntas do diagnóstico: o cliente é citado? Com que fonte? A informação está certa? Quem ganhou espaço? Registre no projeto do cliente. Ferramentas pagas de monitoramento existem; para a carteira local, a conferência manual resolve.

Sinais indiretos: aumento de busca pelo nome da marca, resposta "vi no ChatGPT" à pergunta "como nos conheceu?", tráfego de referência vindo dos assistentes no Analytics.

## Atribuição

Adaptado de `ai-seo`, de coreyhaines31/marketingskills (MIT). Foco em negócio local, roteiro de perguntas e regras de nicho são da Orbe.
