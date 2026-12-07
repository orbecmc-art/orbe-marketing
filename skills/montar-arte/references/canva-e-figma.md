# Canva e Figma

> Verificado em 07/12/2026 · v1.0 · volatilidade: alta

Marcas de origem: [P] fonte primária, [S] secundária, [C] leitura da casa, [NC] não conferido na prática.

Use quando o cliente ou a equipe edita a peça nessas ferramentas, ou quando já existe modelo pronto lá. Para só gerar o PNG, a rota direta é mais leve.

## Canva

Conector oficial do Canva no Claude. Ele precisa estar conectado na conta de quem vai usar: se não estiver na sessão, ofereça a conexão, e não peça login nem senha.

O que o conector faz que interessa à montagem [P]:

| Ferramenta | O que faz | Uso na montagem |
|---|---|---|
| Enviar arquivo | Sobe imagem, PDF ou outro arquivo para a biblioteca do Canva e devolve o identificador | Subir a imagem de fundo e, se preciso, a logo original |
| Preencher modelo | Preenche os campos de um modelo de marca ou de um design que tenha campos de dados, com texto e imagem | **O caminho certo para peça de cliente** |
| Criar design por descrição | Gera um design novo a partir de um texto | Só para rascunho. O Canva decide o layout, então não serve para posição exata |

### O caminho que funciona: modelo com campos

1. **Uma vez por cliente e por formato**, alguém monta o modelo no Canva seguindo a ficha: logo original já aplicada e travada, fontes da marca, caixas de texto e moldura de imagem nas posições certas.
2. No modelo, cada caixa que muda vira um campo de dados com nome igual ao da ficha: `fundo`, `titulo`, `apoio`.
3. A cada peça nova: suba a imagem, preencha o modelo com o identificador da imagem e os textos, e abra o design gerado para conferir.

A logo não passa pelo preenchimento: ela mora no modelo. É o que garante que ninguém a troque nem a deforme.

Limites:

- `[NC]` Modelo de marca com campos de dados depende do plano do Canva. Confira na conta da Orbe antes de prometer a rota.
- Preencher no lugar apaga o conteúdo anterior do design e não tem volta [P]. Gere sempre um design novo, a não ser que a pessoa peça para refazer aquele.
- Fonte da marca que não está no Canva precisa ser enviada ao kit de marca da conta, o que também depende do plano `[NC]`.
- A exportação em PNG sai no tamanho do design. Confira o tamanho do arquivo.

### Sem modelo ainda

Monte a peça pela rota direta, envie o PNG pronto ao Canva como arquivo e deixe o modelo com campos como tarefa de uma vez. Não use a geração por descrição para peça final: ela redesenha o layout.

## Figma

Servidor MCP oficial da Figma, remoto. Escreve no arquivo pela ferramenta `use_figma`, que cria frames, componentes, variáveis e auto layout usando o que já existe no arquivo [P].

O que observar [P]:

- **Imagem não entra por `use_figma`.** A imagem de fundo e a logo sobem por `upload_assets`.
- **Fonte:** só as que estão na conta da Figma. Fonte instalada apenas no computador não aparece para o servidor. Envie a fonte da marca à conta antes.
- **Plano e acesso:** exige plano Professional, Education, Organization ou Enterprise e acesso de edição ao arquivo.
- Cada resposta de ferramenta tem limite de tamanho. Trabalhe um frame por vez.

Sequência seguindo a ficha:

1. Abra o arquivo do cliente e veja quais componentes e estilos já existem (logo como componente, estilos de texto e de cor). Use o que existe, e não crie de novo.
2. Suba a imagem de fundo com `upload_assets`.
3. Com `use_figma`, crie o frame no tamanho da ficha e as camadas na ordem: imagem, forma, textos com o estilo da marca, instância do componente da logo.
4. Peça a captura do frame e compare com o PNG de gabarito da rota direta.
5. A exportação em PNG é feita pela pessoa no Figma, ou pelo conector se a sessão oferecer.

`[NC]` A Orbe ainda não rodou esta sequência. No primeiro uso, anote o que sair diferente.

## Licença e contas

- Cada pessoa usa a própria conta e o próprio assento. Não oriente ninguém a entrar com o login de outra pessoa.
- No Figma, quem edita precisa de assento com permissão de edição no arquivo [P].
- O que for enviado a essas ferramentas fica na nuvem delas. Imagem de paciente ou material sensível do cliente só sobe com autorização de quem responde pela conta.

## Fontes

- Ferramentas do conector do Canva, lidas na própria sessão em 07/12/2026.
- Escrita no canvas pelo servidor MCP da Figma: https://developers.figma.com/docs/figma-mcp-server/write-to-canvas (lida em 07/12/2026)
