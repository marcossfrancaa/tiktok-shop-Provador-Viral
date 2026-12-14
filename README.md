# tiktok-shop-vendas

Skill pro Claude criar vídeos de venda para o **TikTok Shop Brasil** com uma modelo fixa (avatar de IA ou foto sua), no formato selfie no espelho com flash, e entregar o pacote completo para postar.

Você manda a foto ou o link do produto. A skill descreve a peça com as palavras do anúncio, monta o prompt para editar a foto da sua modelo trocando só a roupa, o prompt para animar em 8 segundos (funil AIDA), e entrega a frase de gancho, o botão, o nome do link do carrinho, o título com até 5 hashtags e a música. Antes de entregar, confere tudo contra a referência e contra o anúncio.

## O que vem dentro

| Arquivo | Para quê |
|---|---|
| `SKILL.md` | As regras e o passo a passo |
| `config.exemplo.md` | Modelo da sua configuração (conta, modelo, limites, metas) |
| `referencias/prompts.md` | Modelos de prompt de imagem e vídeo, em inglês |
| `referencias/exemplo-pacote.md` | Um pacote de venda completo de exemplo |
| `referencias/checklist.md` | Conferência antes de entregar |
| `referencias/produtos.md` | Como escolher produto |
| `ferramentas/limpa_video.py` | Tira os metadados do vídeo sem perder qualidade |

## Instalar
1. Baixe: botão **Code > Download ZIP** (ou `git clone`).
2. Coloque a pasta nas skills do Claude (Claude Code: `~/.claude/skills/tiktok-shop-vendas`; no Claude.ai: Configurações > Capacidades > Skills > enviar o zip).
3. Copie `config.exemplo.md` para `config.md` e preencha. Seu `config.md` nunca sobe pro GitHub.
4. Para limpar metadados, precisa de Python 3.10+ e ffmpeg.
5. Peça: "faz um vídeo de venda desse produto" e mande a foto do anúncio.

## Regras que não mudam
- A modelo é sempre a mesma da sua foto de referência. Nunca uma mulher nova "parecida".
- A peça é sempre a da variação exata do anúncio, lisa, sem logo.
- Nada de preço, desconto, estoque, vendas ou avaliações inventados.
- Modelo de IA não finge experiência pessoal, e o vídeo vai com o rótulo de conteúdo de IA.
- Vídeo sem texto queimado: você coloca a frase no aplicativo.

Atualizações em `CHANGELOG.md`. A versão está em `VERSAO`.
