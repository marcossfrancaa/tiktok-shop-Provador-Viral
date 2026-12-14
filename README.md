# Provador Viral

Skill pro Claude criar vídeos de venda de roupa e acessório para o **TikTok Shop Brasil** com uma modelo fixa (avatar de IA ou foto sua) e entregar tudo pronto pra postar.

Você manda a foto ou o link do produto. A skill descreve a peça com as palavras do anúncio, troca só a roupa na foto da sua modelo (rosto, maquiagem, cabelo, corpo, celular na mão e cenário sempre iguais), escolhe um dos formatos que mais vendem e entrega:

- **Modo pronto:** o vídeo final, conferido e sempre com os metadados limpos antes de entregar.
- **Modo prompt:** o prompt da imagem e o prompt do vídeo, em inglês, pra você gerar no Flow ou em outra ferramenta.

E o pacote de conversão em 3 partes:
1. **Frase na tela:** 3 opções, cada uma com um gatilho (curiosidade, POV, data, dor, prova, preço, desconto ou escassez de verdade).
2. **Texto do link do carrinho:** até 20 caracteres, sem o nome da roupa.
3. **Título com SEO + 5 hashtags** pra colar na descrição.

## Pesquisa de virais em toda sessão
Toda sessão começa pesquisando o que está bombando: 10 produtos virais de hoje que cabem no seu nicho e os formatos e frases POV que estão vendendo, com a fonte de cada dado e sem número inventado.

## Análise do seu perfil
A skill pede o link público do seu perfil, analisa os vídeos que você já postou (o que performou, ganchos, capas, ritmo, comentários) e diz o que repetir e o que melhorar nos próximos. Só com dados públicos.

## Crescer a conta
Teste de 3 ganchos por produto, leitura dos números em 48 horas, variações do vídeo que vendeu, calendário de datas comerciais e vídeos respondendo comentários.

## Formatos
Selfie no espelho com flash, provador de corpo inteiro (POV), troca de cor, giro mostrando as costas, detalhe na mão e sem rosto. Sete tipos de POV que vendem, com o jeito de filmar cada um.

## O que vem dentro

| Arquivo | Para quê |
|---|---|
| `SKILL.md` | As regras e o passo a passo |
| `config.exemplo.md` | Modelo da sua configuração (modelo, ferramenta, conta, limites) |
| `referencias/prompts.md` | Prompts de imagem e vídeo por formato, em inglês |
| `referencias/exemplo-pacote.md` | Um pacote completo de exemplo |
| `referencias/analise-perfil.md` | Como analisar os vídeos do seu perfil |
| `referencias/calendario.md` | Datas comerciais e o que vende em cada uma |
| `referencias/checklist.md` | Conferência antes de entregar |
| `referencias/produtos.md` | Pesquisa dos 10 produtos virais do dia e como escolher |
| `atualizar.py` | Confere se tem versão nova no GitHub e atualiza sem mexer no seu config |
| `ferramentas/limpa_video.py` | Tira os metadados do vídeo sem perder qualidade |

## Instalar
1. Baixe: botão **Code > Download ZIP** (ou `git clone`).
2. Coloque a pasta nas skills do Claude (Claude Code: `~/.claude/skills/provador-viral`; no Claude.ai: Configurações > Capacidades > Skills > enviar o zip).
3. Copie `config.exemplo.md` para `config.md` e preencha. Seu `config.md` nunca sobe pro GitHub.
4. Para limpar metadados, precisa de Python 3.10+ e ffmpeg.
5. Peça: "faz um vídeo de venda desse produto" e mande a foto do anúncio.
6. Toda sessão a skill roda `atualizar.py` e só segue com a versão mais nova do repositório. Se instalou pelo zip no Claude.ai e ela avisar de versão nova, envie o zip novo.

## Regras que não mudam
- Vídeo nunca com cara de IA: tem que parecer filmado com celular, em casa (pele real, luz de casa, movimento humano). No modo prompt, a entrega sempre termina com o comando pra limpar os metadados antes de postar.
- A modelo é sempre a mesma da sua foto de referência. Nunca uma mulher nova "parecida".
- A peça é sempre a da variação exata do link, sem mudar, tirar ou adicionar nada, num cenário que não muda. Qualquer diferença do anúncio reprova o vídeo.
- Nada de preço, desconto, cupom, estoque, vendas ou avaliações inventados.
- Segue as políticas do TikTok Shop: sem promessa falsa, sem mandar pra fora, sem voz de IA, com rótulo de IA quando a modelo é avatar.
- Vídeo sem texto queimado: você coloca a frase no aplicativo.

Atualizações em `CHANGELOG.md`. A versão está em `VERSAO`.
