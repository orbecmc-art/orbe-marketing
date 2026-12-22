# Regras da marca: o arquivo `brandkit-<cliente>.md`

> Verificado em 22/12/2026 · v1.1 · volatilidade: baixa

É o arquivo que deixa a marca regrada dentro do projeto do cliente. Quem lê é a equipe e, principalmente, as outras skills: `design-documentos` tira dele os tokens, `criar-conteudo` e `copy` tiram a voz, `criativos-anuncio` tira o que pode e o que não pode aparecer. Por isso ele é curto, imperativo e sem adjetivo de apresentação. Frase de manual.

Três regras do arquivo:

1. **Só entra o que tem fonte.** Cada bloco diz de onde veio: manual do cliente, arquivo de logo medido, site, perfil, resposta da equipe. Dedução leva `[SUPOSIÇÃO: ...]`. Lacuna leva `[FALTA: ...]`.
2. **Valor exato.** HEX com seis dígitos, nome de fonte com peso, nome de arquivo como está na pasta.
3. **O que não existe é dito.** A lista do que a marca não tem vale tanto quanto a lista do que tem.

## Como preencher

| Seção | De onde tirar | Erro comum |
|---|---|---|
| Fonte de verdade | Lista dos materiais recebidos, com data | Misturar manual antigo com logo novo sem dizer qual vale |
| Essência | Briefing, site, bio, fala do dono na reunião | Escrever posicionamento que o cliente nunca disse |
| Voz e escrita | `voz-e-escrita.md`, sobre legendas e textos reais do cliente | Lista de adjetivos sem frase de exemplo |
| Logo | Saída de `scripts/inventario_marca.py`, conferida no olho | Listar versão que não existe na pasta |
| Cores | Manual ou SVG. Sem eles, cor medida e confirmada em caixa pelo responsável da conta | HEX de memória. Pantone ou CMYK inventado |
| Papéis da cor | Tabela de contraste do script | Cor de marca em texto pequeno sem contraste |
| Tipografia | Manual, arquivo de fonte, inspeção do site | Nomear fonte "parecida" como se fosse a oficial |
| Imagem | Fotos aprovadas e feed atual | Regra genérica que serve para qualquer marca |
| Formatos | Canais ativos do briefing | Listar formato que o cliente não usa |
| Usos proibidos | Manual, erros já vistos nas peças do cliente e regra de conselho | Esquecer a restrição do nicho regulado |

### Os dois papéis da cor

Toda marca tem pelo menos uma cor que identifica mas não lê bem em algum fundo. Meça a cor principal contra o fundo claro e contra o fundo escuro da marca. Onde der menos de 4,5:1, ela não carrega texto pequeno naquele fundo, e o arquivo precisa dizer qual cor assume a leitura ali. Exemplo de redação: "O âmbar marca o destaque. Sobre branco ele não lê (2,0:1): em fundo claro, texto e ícone vão em verde."

### O parágrafo do que não existe

Feche a seção de logo com a lista do que a marca não tem e a ordem do que fazer: "Não existe versão vertical, monocromática nem símbolo isolado. Se a peça pedir, avisar e pedir o arquivo ao cliente. Nunca recortar, remontar ou recolorir."

### Tokens para as outras skills

O bloco "Tokens" repete as cores e fontes com os nomes que `../../design-documentos/assets/documento-base.html` usa em `:root`. É copiar e colar. Se a fonte da marca não está em `../../design-documentos/assets/fontes`, escreva a substituta escolhida e marque `[FALTA: arquivo da fonte]`.

## Modelo

Copie daqui para baixo e preencha. Apague as linhas que não se aplicam, sem deixar campo vazio.

```markdown
# Brandkit · <Cliente>

Versão <1.0> · <DD/MM/AAAA> · responsável na Orbe: <nome>
Fonte única da identidade de <Cliente> neste projeto. Não improvisar cor, fonte, logo ou tom. O que não estiver aqui, perguntar antes de criar.

## 1. Fonte de verdade

| Material | Data | Situação |
|---|---|---|
| <manual, pasta de logos, site, perfil> | <data> | <oficial, desatualizado, parcial> |

Em conflito, vale: <o que vence>.
Cores principais: <confirmadas por quem e quando, ou [SUPOSIÇÃO: medidas, sem confirmação]>.
Decisões de identidade aprovadas: <quem, quando, o quê> ou "nenhuma mudança aprovada".

## 2. Essência

- O que é: <uma linha>
- Para quem: <público>
- Promessa: <o que a marca sustenta, com a prova>
- Território: <o assunto em que a marca tem direito de falar>
- Fora do território: <o que não combina>

## 3. Voz e escrita

Personalidade, em traços com definição:

| Traço | Na prática |
|---|---|
| <traço> | <como isso aparece em uma frase> |

Tom por contexto:

| Contexto | Frase de referência | Nota |
|---|---|---|
| Conteúdo | "<frase>" | <o que ela faz> |
| Venda | "<frase>" | |
| Atendimento | "<frase>" | |

Regras de escrita: <pessoa e tratamento · tamanho de frase · emoji · pontuação · maiúsculas · números · palavras da casa · palavras proibidas>.
Evitar: <três exemplos escritos do que a marca não diz>.
Restrição de conselho ou de plataforma: <regra e fonte> ou "não se aplica".

## 4. Logo

| Arquivo | Formato | Tamanho | Conteúdo | Fundo |
|---|---|---|---|---|
| `<nome-do-arquivo>` | <SVG, PNG> | <px ou viewBox> | <até 6 palavras> | <claro, escuro> |

Qual usar:

| Situação | Fundo claro | Fundo escuro |
|---|---|---|
| Documento e apresentação | `<arquivo>` | `<arquivo>` |
| Post e carrossel | | |
| Avatar e favicon | | |
| Vídeo, cartela final | | |

Respiro mínimo: <medida e fonte, ou proposta marcada>.
Tamanho mínimo: <px e mm>.
Não existe: <versões que a marca não tem>. Se a peça pedir, avisar e pedir o arquivo.
Nunca: recolorir, esticar, girar, aplicar sombra ou efeito, cortar, sobrepor a fundo com ruído, redesenhar por geração de imagem.

## 5. Cores

| Nome | HEX | RGB | Papel | Fonte |
|---|---|---|---|---|
| <nome> | #<000000> | <r g b> | <fundo, texto, destaque, apoio> | <manual, SVG, medida> |

Proporção: <por exemplo 70% cor de fundo, 20% neutro, 10% destaque> <fonte ou proposta>.

Pares legíveis, com contraste medido:

| Texto | Fundo | Contraste | Uso |
|---|---|---|---|
| #<...> | #<...> | <0,0>:1 | <texto, só título> |

Pares proibidos: <par e contraste>.
Papéis: <qual cor carrega texto em fundo claro e qual em fundo escuro>.
CMYK e Pantone: <valores do manual> ou "não especificado. Não converter por conta própria".

## 6. Tipografia

| Papel | Família | Peso | Tamanho de referência | Entrelinha |
|---|---|---|---|---|
| Título | | | | |
| Texto | | | | |
| Número e dado | | | | |

Licença e arquivo: <livre, paga com arquivo fornecido, paga sem arquivo>.
Substituta quando o arquivo não estiver disponível: <família> [marcar como troca].
Regras: <caixa alta, alinhamento, largura de linha, o que nunca fazer>.

## 7. Elementos e composição

- Elementos gráficos da marca: <ponto, fio, padrão, moldura> e a regra de uso de cada um.
- Grade e margens: <colunas, margem em peça de 1080 px, base de espaçamento>.
- Um elemento de destaque por peça: <qual>.

## 8. Imagem

- Fotografia: <luz, enquadramento, fundo, tratamento de cor>.
- Pessoas: <quem aparece, autorização de imagem, o que o conselho permite>.
- Não usar: <banco de imagem genérico, antes e depois, IA apresentada como real, o que mais valer>.

## 9. Formatos em uso

| Peça | Tamanho | Observação |
|---|---|---|
| Post | 1080 x 1350 | |
| Story e vertical | 1080 x 1920 | área livre para a interface |
| <outras> | | |

## 10. Tokens

--papel: #<...>; --tinta: #<...>; --tinta-suave: #<...>; --linha: #<...>;
--fundo-suave: #<...>; --marca: #<...>; --sobre-marca: #<...>; --alerta: #<...>;
--fonte-titulo: "<família>"; --fonte-texto: "<família>"; --fonte-numero: "<família>";

## 11. Checagem antes de entregar qualquer peça

1. A fonte é a da marca, no peso certo?
2. Toda cor saiu da tabela, com cada uma no papel certo para o fundo?
3. O arquivo de logo é o indicado para a situação e para o fundo?
4. O texto soa como as frases de referência e passa na lista do que evitar?
5. A peça respeita a restrição do conselho ou da plataforma?

Qualquer "não", corrigir antes de entregar.

## Pendências

- [FALTA: ...]
- [SUPOSIÇÃO: ...]
```

## Tamanho e manutenção

- O arquivo fica entre uma e três páginas. Se passar disso, o detalhe está no lugar errado: manual é no PDF, regra é aqui.
- Mudou a identidade com aprovação: suba a versão, troque a data e registre a decisão na seção 1. Depois atualize as peças.
- No projeto do cliente no claude.ai, o arquivo sobe no conhecimento do projeto junto com o briefing. As instruções do projeto já mandam segui-lo (ver `../../novo-cliente/references/instrucoes-modelo.md`).

---

Estrutura da casa. A ideia de um arquivo de marca curto, lido por outras skills, com índice de arquivos, tabela "qual usar", declaração do que não existe e checagem final foi estudada no material de design system e marca da mentoria Agência de Valor, sem cópia de texto ou código. Ver `LICENCAS-TERCEIROS.md`.
