# Como instalar o Orbe Marketing

Guia para a equipe da Orbe. Conferido na documentação da Anthropic em 07/12/2026.

O repositório é público: `https://github.com/orbecmc-art/orbe-marketing`. Ninguém precisa de conta no GitHub nem de convite para instalar.

O plugin é um só e tem três caminhos de instalação. Use um caminho por pessoa. Instalar por dois caminhos na mesma conta faz o plugin aparecer duplicado.

| Caminho | Para quem | Atualização |
|---|---|---|
| A. Pelo link, no app Claude | Quem usa o app Claude no computador (Cowork) ou o claude.ai | Automática, se ligada |
| B. Pelo Claude Code | Quem usa o Claude Code no terminal | Automática, se ligada |
| C. Pelo arquivo zip | Quem não conseguir pelos outros dois | Manual, enviando o zip novo |

## Caminho A. Pelo link, no app Claude

1. Abra **Customize** na barra lateral e depois **Plugins**.
2. Clique em **Add marketplace** e cole `orbecmc-art/orbe-marketing`.
3. O plugin Orbe Marketing aparece na lista. Clique nele e em **Install**.
4. No marketplace `orbe`, ligue **Sync automatically** para receber as versões novas. Sem isso, clique em **Check for updates** quando avisarem que saiu versão.

O plugin fica salvo na sua conta e vale também para o chat e para o Claude Code.

## Caminho B. Pelo Claude Code

No terminal:

```
claude plugin marketplace add orbecmc-art/orbe-marketing
claude plugin install orbe-marketing@orbe
```

Confira com `claude plugin list`: deve aparecer `orbe-marketing@orbe`, com a versão e "enabled".

Para atualizar: `claude plugin marketplace update orbe`. Para a atualização vir sozinha, abra `/plugin` em uma sessão, entre em **Marketplaces**, escolha `orbe` e ligue a atualização automática.

Se a instalação ou a atualização falhar por causa do GitHub em um computador sem chave SSH, rode os comandos com `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` na frente.

## Caminho C. Pelo arquivo zip

1. Receba o arquivo `orbe-marketing-vX.Y.Z.zip` de quem cuida do plugin.
2. Abra **Customize** e depois **Plugins**.
3. Escolha a opção de enviar arquivo e selecione o zip.

Para atualizar, envie o zip da versão nova pelo mesmo caminho.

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

## Para o dono da conta

A sincronização pela organização no claude.ai (Organization settings > Plugins & skills > Sync from GitHub), que instala o plugin para a equipe inteira de uma vez, só aceita repositório privado ou interno. Com o repositório público, ela não está disponível. Se um dia o repositório voltar a ser privado, esse passa a ser o caminho recomendado nos planos Team e Enterprise.
