# Como instalar o Orbe Marketing

Guia para a equipe da Orbe. Conferido na documentação da Anthropic em 07/12/2026.

O plugin é um só e tem três caminhos de instalação. Use um caminho por pessoa. Instalar por dois caminhos na mesma conta faz o plugin aparecer duplicado.

| Caminho | Para quem | Quem faz | Precisa de GitHub? |
|---|---|---|---|
| A. Pela organização | Toda a equipe, de uma vez | O dono da conta (Owner), uma vez | Não |
| B. Pelo arquivo zip | Quem usa o app Claude no computador (Cowork) ou o claude.ai | Cada pessoa | Não |
| C. Pelo Claude Code | Quem usa o Claude Code no terminal | Cada pessoa | Sim, com acesso ao repositório |

O caminho A é o recomendado: ninguém da equipe instala nada e a atualização chega sozinha. Ele existe nos planos Team e Enterprise.

## Caminho A. Pela organização (o Owner faz uma vez)

1. Entre no claude.ai com a conta de Owner e abra **Organization settings > Plugins & skills**.
2. Clique em **Add** e depois em **Sync from GitHub**.
3. Se aparecer **Connect to GitHub**, clique e autorize.
4. Procure o repositório `orbecmc-art/orbe-marketing`. Se ele não estiver na lista, clique em **Install the Claude GitHub App**, dê acesso a esse repositório no GitHub e volte.
5. Deixe **Sync automatically** ligado.
6. Em **Default access**, escolha **Installed by default**. Assim o plugin já aparece instalado para todo mundo, no chat, no Cowork e no Claude Code de quem entra com a conta da Orbe.
7. Clique em **Create** e espere o **Last synced** sair de "Syncing...".

A equipe não precisa de conta no GitHub nem de acesso ao repositório. Cada pessoa vê o plugin em **Customize > Plugins** na próxima sessão.

Se uma versão nova não chegar sozinha, o Owner abre a aba **Marketplaces**, entra no marketplace `orbe` e clica em **Re-sync**.

## Caminho B. Pelo arquivo zip (cada pessoa)

1. Receba o arquivo `orbe-marketing-vX.Y.Z.zip` de quem cuida do plugin.
2. No app Claude ou no claude.ai, abra **Customize** na barra lateral e depois **Plugins**.
3. Escolha a opção de enviar arquivo e selecione o zip.
4. Abra o plugin instalado e confira que as 15 skills aparecem.

O plugin fica salvo na sua conta e vale também para o chat e para o Claude Code. Para atualizar, envie o zip da versão nova pelo mesmo caminho.

## Caminho C. Pelo Claude Code (cada pessoa)

Antes, uma vez só:

1. Tenha uma conta no GitHub e peça ao Gabriel acesso de leitura ao repositório `orbecmc-art/orbe-marketing`. Aceite o convite que chega por e-mail.
2. No terminal, entre no GitHub: `gh auth login` e depois `gh auth setup-git`. Se o comando `gh` não existir, instale com `brew install gh` no Mac.

Para instalar, no terminal:

```
claude plugin marketplace add orbecmc-art/orbe-marketing
claude plugin install orbe-marketing@orbe
```

Confira com `claude plugin list`: deve aparecer `orbe-marketing@orbe`, com a versão e "enabled".

Para atualizar: `claude plugin marketplace update orbe`. Para a atualização vir sozinha, abra `/plugin` em uma sessão, entre em **Marketplaces**, escolha `orbe` e ligue a atualização automática.

Se a instalação reclamar de acesso ao GitHub, confira se o convite foi aceito e rode de novo `gh auth setup-git`. Em computador sem chave SSH do GitHub, rode os comandos com `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` na frente.

## Como testar

1. Abra uma conversa ou sessão nova. A que já estava aberta não carrega plugin novo.
2. Digite `/arte` ou `/novo-cliente`. Se não aparecer, use o nome completo: `/orbe-marketing:arte`.
3. A skill deve abrir uma caixa de seleção com as primeiras perguntas. Se ela perguntar em texto, o ambiente não tem a caixa: avise quem cuida do plugin.

## O que cada computador precisa

Para conversar, planejar e escrever, nada além do Claude. Para gerar PDF e PNG (brand kit, documentos) e para copiar uma página do ar (sem-cara-de-ia), o computador precisa de Google Chrome, poppler, Pillow e, em um caso, Node com Playwright. A lista está na seção Instalação do `README.md`. Sem essas ferramentas, as skills fazem o resto e avisam o que não foi gerado.

## Dúvidas comuns

- **O plugin apareceu duas vezes.** Foi instalado por dois caminhos. Fique com um e remova o outro em **Customize > Plugins** ou com `claude plugin uninstall orbe-marketing@orbe`.
- **Instalei e a skill não aparece.** Abra uma sessão nova.
- **A versão não mudou depois da atualização.** A versão nova só chega quando o número em `.claude-plugin/plugin.json` sobe. Confira o número com quem cuida do plugin.
