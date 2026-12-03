# Blog, onda 1: visão geral dos briefings

**Pesquisa:** google.com.br (pt-BR, Brasil), 03/12/2026, pelo navegador. Todos os concorrentes citados foram lidos por
inteiro, exceto os que estão marcados como "não lido". Os volumes vêm do Ubersuggest (dez/2026).
**Estratégia-mãe:** `estrategia-conteudo-blog.md`.

| # | Post | Briefing | URL | Keyword principal (vol./mês) | Ordem de publicação |
|---|---|---|---|---|---|
| 1 | Suporte do Google Meu Negócio | `blog-suporte-google-meu-negocio.md` | /blog/suporte-google-meu-negocio/ | suporte google meu negocio (720) | 2º |
| 2 | Como fazer sua empresa aparecer no Google | `blog-como-fazer-minha-empresa-aparecer-no-google.md` | /blog/como-fazer-minha-empresa-aparecer-no-google/ | como fazer minha empresa aparecer no google (~340 no cluster) | 3º |
| 3 | Como aparecer no ChatGPT | `blog-como-aparecer-no-chatgpt.md` | /blog/como-aparecer-no-chatgpt/ | como aparecer no chatgpt (sem dado) | **1º** (ver abaixo) |
| 4 | Google Meu Negócio é gratuito? | `blog-google-meu-negocio-gratuito.md` | /blog/google-meu-negocio-gratuito/ | google meu negocio gratuito (3.600) + o que é/como funciona (~1.370) | 4º |
| 5 | Avaliações no Google Meu Negócio | `blog-avaliacoes-google-meu-negocio.md` | /blog/avaliacoes-google-meu-negocio/ | avaliação google meu negocio (~1.020) | 5º |
| 6 | Como criar o Google Meu Negócio | `blog-como-criar-google-meu-negocio.md` | /blog/como-criar-google-meu-negocio/ | criar google meu negocio (~2.880 no cluster) | 6º |

**Status (03/12/2026):** os 6 posts estão escritos em `src/blog/<slug>/index.njk`, no layout `layouts/post.njk`. A seção de teste com perguntas ao ChatGPT (post 3) ficou de fora até alguém rodar o teste. Os prints da interface do Google ainda não entraram.

**Ordem:** o post do ChatGPT sai primeiro. O perfil de empresas da OpenAI (10/11/2026) **já funciona no Brasil**, e a Mori
reivindicou o perfil de um cliente, com painel real nos prints. O único concorrente em português sobre o recurso (Vivaz,
01/12/2026) não tem prints nem dados, e diz que o Brasil "ainda não tem resposta fechada". Publicar rápido é o que faz a
Mori virar a fonte citada.

---

## O que a SERP mostrou em todos os temas

1. **O Google responde sozinho.** A visão geral por IA aparece em 5 das 6 buscas e responde o básico ("é gratuito",
   "crie e verifique o perfil"). Quem só repete o básico não ganha clique nem citação. O post precisa trazer o que a visão
   geral não traz: prática, erro real, regra que muda o resultado, prova.
2. **As páginas oficiais do Google ocupam as primeiras posições** em gratuito, criar, avaliação e suporte. Não dá para
   tirar o Google de lá. A disputa real é pelas posições 3 a 8 e pela citação na visão geral.
3. **A visão geral por IA cita muito YouTube, Instagram e Reddit**, além do Google. Em "criar" e "empresa aparecer",
   a maioria das fontes citadas é vídeo. **Decisão (03/12/2026): a Mori não vai produzir vídeos.** Isso deixa uma porta
   fechada, principalmente no post "como criar". Para compensar: prints anotados de cada tela, com legenda descritiva,
   passos numerados e tabelas, que são os formatos que as IAs extraem do texto. Se um dia a Mori gravar vídeos, os posts 2, 5 e 6
   são os que mais ganham.
4. **Os concorrentes que ranqueiam são pequenos** (Adriano Gianini, EasyDev, Chagas Web, ADLocal, E-Dialog, NYX, Nova
   Ação, Studio Visual). Sobram poucos portais grandes. Isso confirma que a Mori pode competir agora nesses termos.
5. **O padrão de erro dos concorrentes:** prazos sem fonte, caminho de menu errado, nome antigo do produto, regras do
   Google trocadas (verificação "por escolha", categorias "até 9", empresa online "pode ter perfil"). **A precisão é o
   diferencial.** Cada regra deve vir com link para a página oficial e a data em que foi conferida.

## Padrão obrigatório dos 6 posts

**Nome do produto.** As pessoas buscam "Google Meu Negócio", mas o nome oficial é "Perfil da Empresa no Google". Usar
"Google Meu Negócio" no title, H1 e URL, porque é o que se busca. Na primeira frase, dizer "o Perfil da Empresa no Google
(antigo Google Meu Negócio)". Depois disso, alternar os dois nomes. Isso ensina as IAs que os dois são a mesma coisa.

**Abertura que vira citação.** Logo abaixo do H1 vem a resposta direta, em 40 a 60 palavras e sem introdução. É o trecho que a
visão geral e o ChatGPT copiam.

**Bloco "Conferido em".** Logo depois da resposta direta, uma linha: "Regras conferidas na Central de Ajuda do Google em
DD/MM/AAAA." Atualizar sempre que o post for revisado. É um sinal de confiança que nenhum concorrente usa.

**Autor e data.** Byline "Por Gabriel Arruda" com link para /sobre/fundador/, data de publicação e de atualização visíveis,
schema `BlogPosting` com `author` (Person, `sameAs` LinkedIn) e `dateModified`. Não usar FAQPage para ganhar destaque
no Google, porque não há benefício confirmado. As perguntas frequentes ficam como H3 normais.

**Prova da Mori.** Todo post tem pelo menos 1 elemento que só a Mori tem: print real, caso de cliente, erro visto em
diagnóstico. Os números aprovados para uso estão abaixo. Não inventar números novos.

**Separar fato de opinião.** Regras do Google e da OpenAI viram "o Google diz", com link. A experiência da Mori vira "o que
vemos nos perfis que gerenciamos". Pesquisas de terceiros só entram com fonte primária e ano. Nada de prazo garantido
(regra da marca).

**Imagens (sem vídeo).** Prints da interface atual (com dados de cliente borrados), cada um com legenda que descreve o passo
e alt text descritivo, com a keyword principal em pelo menos uma imagem.

**CTA.** WhatsApp com mensagem pré-preenchida citando o post e o parâmetro `origem=blog/<slug>` no evento do GTM.
Também o CTA final padrão (`partials/cta-final.njk`).

## Provas da Mori aprovadas para uso (vêm das páginas de case do site)

| Cliente | Dado | Onde está |
|---|---|---|
| PJ Odontologia | Maps: 9ª posição → Top 3 (Vila Maria) e 28ª → Top 6 (Tatuapé). Avaliações: 650 → mais de 760 e 110 → mais de 200. Nos 3 primeiros meses: +90% de cliques no WhatsApp, +65% de ligações, +140% de cliques no site. Citada por Gemini, ChatGPT, Perplexity e Claude. As IAs são o 3º canal de aquisição do site | /cases/pj-odontologia/ (prints em `assets/img/cases/pj-odontologia-geo-print-*.webp`) |
| Barbearia (cliente, dez/2025) | Depois da estratégia de avaliações, em 2 meses: +110% de chamadas, +127% de cliques no site, 134 interações/mês | /servicos/gestao-de-avaliacoes/ |
| Spazio Spindola | Print no modo IA do Google e print do Search Console | `assets/img/cases/spazio-spindola-*.webp` |
| FHENG (B2B) | Do zero a mais de 20 leads orgânicos em 3 meses | /cases/fheng/ |
| 2Live | 20 leads/mês, cliques de 797 para 3,18 mil (+299%) | /cases/2live/ |
| Clínica odontológica (anônima) com perfil reivindicado no ChatGPT | 28 dias (2 a 29/11/2026): 96 menções (+860%), 6 visualizações do perfil, 10 cliques no site (+400%) | `briefings/prints/chatgpt-central-negocios-insights-cliente.png` |
| Pesquisa externa | 93% mais contatos no Top 3 (SOCi Research, 2024) | já usado no site |

## Matriz de links internos da onda 1

| De ↓ / Para → | Suporte | Aparecer | ChatGPT | Gratuito | Avaliações | Criar |
|---|---|---|---|---|---|---|
| Suporte | | | | ✓ | ✓ | ✓ |
| Aparecer | ✓ | | ✓ | ✓ | ✓ | ✓ |
| ChatGPT | | ✓ | | | ✓ | |
| Gratuito | ✓ | ✓ | | | ✓ | ✓ |
| Avaliações | ✓ | ✓ | ✓ | | | |
| Criar | ✓ | ✓ | | ✓ | ✓ | |

Enquanto um post ainda não estiver no ar, o link fica de fora. Ao publicar cada post, voltar nos anteriores e incluir os links que
faltam. O hub /servicos/google-meu-negocio/ ganha o bloco "Guias relacionados" com os posts 1, 4, 5 e 6.

## O que ainda falta (atualizado em 03/12/2026)

Respondido: sem vídeos. O perfil de empresas no ChatGPT funciona no Brasil. A Mori **não** vai reivindicar o próprio perfil agora.
Os prints do ChatGPT estão em `briefings/prints/`. Os casos de suporte entram como **exemplos ilustrativos**, identificados como tais.

Ainda falta, sem bloquear a escrita:
1. **Prints da interface atual do Perfil da Empresa**: verificação, "Receba mais avaliações", QR code, ferramenta de
   contestação (sem dados de cliente). Quem escreve pode tirar esses prints num perfil de cliente que a Mori gerencia.
2. ~~Placa de avaliação com QR~~ **Pronta** como ferramenta aberta em `/ferramentas/placa-avaliacao-google/` (decisão
   de 03/12/2026). Os posts 5 (avaliações) e 6 (criar) devem linkar para ela.
3. O cliente do painel do ChatGPT é uma clínica odontológica (respondido).
