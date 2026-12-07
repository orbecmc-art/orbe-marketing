# Auditoria técnica

> Verificado em 07/12/2026 · v1.0 · volatilidade: média

Roteiro para descobrir por que um site não aparece, perdeu tráfego ou está pronto para ir ao ar. A ordem é a de prioridade: problema de cima invalida o trabalho de baixo.

## Como coletar

Do mais completo para o mais simples. Use o que estiver disponível e diga qual foi.

1. **Search Console do cliente:** indexação, desempenho por página e consulta, experiência, ações manuais. É a fonte mais confiável.
2. **Rastreador:** Screaming Frog ou equivalente. Se a CLI SEOmator estiver instalada (`seomator audit <url> --crawl -m 50 --format llm`, pacote `@seomator/seo-audit`, licença MIT, exige Node 20 ou mais novo), ela roda cerca de 400 regras em 20 categorias e devolve nota e correções. Instalar ferramenta na máquina de alguém só com autorização.
3. **PageSpeed Insights** para velocidade no celular, página por página.
4. **Manual, com navegação:** abrir as páginas principais, ver o código, o robots.txt e o sitemap. Cobre o essencial em site pequeno.

Sem acesso a nada disso, entregue o roteiro abaixo como checklist para quem cuida do site.

## 1. O site pode ser encontrado e lido?

| Checagem | Como ver | Problema típico |
|---|---|---|
| Páginas indexadas | Search Console, relatório de páginas; ou busca `site:dominio.com.br` como indício | Site inteiro fora por marcação noindex esquecida do desenvolvimento |
| robots.txt | `dominio.com.br/robots.txt` | Bloqueio geral, bloqueio de pasta de imagens ou de scripts |
| Sitemap | `dominio.com.br/sitemap.xml`, enviado no Search Console | Inexistente, com páginas que redirecionam ou dão erro |
| Código de resposta | Rastreador | Página importante com erro 404, erro de servidor ou redirecionamento em cadeia |
| Conteúdo sem script | Ver o código-fonte | Texto que só aparece depois de script; alguns rastreadores, inclusive de IA, não executam |
| HTTPS | Cadeado no navegador | Certificado vencido, mistura de conteúdo seguro e não seguro |
| Versão única | Testar com e sem www, com e sem barra | Mais de uma versão respondendo sem redirecionar |
| Ação manual | Search Console | Penalidade por prática vedada |

## 2. Cada página diz o que é?

| Checagem | Regra |
|---|---|
| Título da página | Único por página, com o assunto na frente, até cerca de 60 letras |
| Descrição | Única, até cerca de 155 letras |
| H1 | Um por página |
| Canônica | Aponta para a própria página, salvo duplicata intencional |
| Idioma | `lang="pt-BR"` |
| Páginas duplicadas ou quase iguais | Juntar, ou apontar a canônica |
| Página rasa | Sem conteúdo próprio: enriquecer, juntar ou tirar do índice |
| Endereços | Curtos, legíveis, com hífen, sem parâmetro desnecessário |

## 3. O site é rápido e estável no celular?

Métricas essenciais da web, medidas em uso real quando houver dado:

| Métrica | O que mede | Bom |
|---|---|---|
| LCP | Tempo até o maior elemento aparecer | até 2,5 s |
| INP | Resposta à interação | até 200 ms |
| CLS | Estabilidade visual | até 0,1 |

Causas mais comuns na carteira:

- Imagem enorme na primeira tela. Converter para WebP ou AVIF, dimensionar, pré-carregar a principal.
- Carrossel e vídeo automático no topo.
- Excesso de scripts de terceiros: chat, pixel duplicado, widget.
- Fonte carregada de forma que atrasa o texto.
- Hospedagem lenta.
- Imagem sem largura e altura declaradas, que empurra o conteúdo.

No celular: letra legível, botões com área de toque suficiente, nada que estoure a largura da tela, sem janela que cubra o conteúdo ao entrar.

## 4. As páginas se ligam?

- Toda página importante a até três cliques da home.
- Nenhuma página órfã.
- Texto de link que descreve o destino.
- Links quebrados corrigidos.
- Redirecionamentos diretos, sem cadeia.
- Trilha de navegação em sites com hierarquia.
- Página de erro 404 útil, com caminho de volta.

## 5. Dados estruturados

| Tipo | Onde |
|---|---|
| LocalBusiness (ou subtipo: Dentist, MedicalClinic, LegalService, RealEstateAgent, Store) | Home e páginas de unidade |
| Service | Páginas de serviço |
| Product, com oferta e avaliação | Páginas de produto |
| FAQPage | Páginas com perguntas e respostas visíveis |
| Article, com autor | Artigos |
| BreadcrumbList | Páginas internas |
| Person | Página do profissional |

A marcação precisa corresponder ao que está visível. Valide no Teste de Resultados Avançados do Google e no validador do Schema.org. A exibição de resultado avançado é decisão do Google e mudou para alguns tipos nos últimos anos; marcação correta ajuda a máquina a entender mesmo quando não gera destaque visual.

## 6. Imagens

Texto alternativo descritivo, nome de arquivo legível, formato moderno, carregamento adiado fora da primeira tela, dimensões declaradas.

## 7. Confiança e experiência

- Autor identificado com credencial em conteúdo de saúde, direito e finanças.
- Página "sobre", contato, endereço e CNPJ.
- Política de privacidade e aviso de cookies sem cobrir o conteúdo.
- Avaliações e provas reais.
- Datas de publicação e revisão.

## 8. Compartilhamento

Título, descrição e imagem de compartilhamento (Open Graph) em todas as páginas importantes. É o que aparece quando o link é enviado no WhatsApp, e na carteira isso acontece o tempo todo.

## 9. Medição

Analytics e Search Console instalados e verificados, eventos de toque em WhatsApp, telefone e envio de formulário, pixel sem duplicação.

## Migração e site novo

Antes de trocar de plataforma, domínio ou estrutura:

1. Lista de todos os endereços atuais com tráfego e links.
2. Mapa de redirecionamento, de cada endereço antigo para o novo equivalente.
3. Títulos, descrições e conteúdo preservados onde funcionam.
4. Ambiente de teste bloqueado para buscadores, e o bloqueio removido na publicação.
5. Sitemap novo enviado no dia.
6. Acompanhamento diário de erros no Search Console por quatro semanas.

## Como priorizar

| Prioridade | Critério | Exemplos |
|---|---|---|
| Crítica | Impede o site de aparecer | noindex geral, robots bloqueando, erro de servidor, ação manual |
| Alta | Afeta as páginas que vendem | Página de serviço sem título próprio, lenta, sem versão única |
| Média | Melhora entendimento e clique | Dados estruturados, descrições, links internos |
| Baixa | Higiene | Texto alternativo em imagem decorativa, endereços antigos sem tráfego |

## Entrega

```markdown
# Auditoria técnica · <site> · <data>

**Como foi coletado:** <fontes e limites>
**Leitura rápida:** <os três problemas que mais custam>

| # | Problema | Onde (endereços) | Impacto | Correção | Prioridade | Quem faz |

**O que está bem**
**O que não foi possível verificar**
**Próximo passo**
```

Correção escrita para quem vai executar. Se for o desenvolvedor do cliente, com o detalhe técnico. Se for o dono, com o que pedir ao desenvolvedor.

## Atribuição

Categorias e ordem de prioridade adaptadas de seo-audit-skill, da SEOmator (MIT), e de `seo-audit`, de coreyhaines31/marketingskills (MIT).
