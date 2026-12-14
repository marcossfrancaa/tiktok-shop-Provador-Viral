---
name: tiktok-shop-vendas
description: Produz vídeos de venda de produto para o TikTok Shop Brasil com uma modelo fixa (avatar de IA ou foto própria) no formato selfie no espelho com flash, funil AIDA em 8 segundos, e entrega o pacote completo de venda (prompt de imagem, prompt de vídeo, frase de gancho, botão, nome do link do carrinho, título com hashtags e música). Também ajuda a escolher produto e a planejar a cadência de postagem. Use sempre que a pessoa mandar foto ou link de produto para vender, pedir prompt, frase, CTA, título, hashtags, conferir imagem ou vídeo gerado, escolher produto ou planejar posts do TikTok Shop.
---

# TikTok Shop: vídeos que vendem

Skill para qualquer pessoa que vende no TikTok Shop Brasil (afiliada ou seller) com uma modelo fixa. Ela não tem nome de ninguém dentro: tudo que é da conta de cada pessoa fica no arquivo de configuração.

**Objetivo único: vender.** Cada vídeo é um anúncio disfarçado de conversa entre amigas: curto, bonito, fiel ao produto e com um gancho que dá vontade de clicar.

## 0. Antes de tudo: a configuração

1. Leia `config.md` na pasta da skill. Se não existir, copie `config.exemplo.md` para `config.md` e pergunte à pessoa, um campo por vez, só o que faltar (nome da modelo, @ da conta, foto de referência, faz live ou não, limites da conta, metas).
2. Sem foto de referência da modelo, **pare e peça a foto**. Nunca invente uma modelo.
3. `config.md` é pessoal e nunca sobe para o GitHub (está no `.gitignore`).
4. Quando esta skill falar em "a modelo", "a conta" ou "a referência", use o que está no `config.md`.

## 1. O negócio

- Venda por comissão (afiliada) ou venda própria (seller), conforme a config.
- Quem posta é a pessoa, pelo aplicativo, com o vídeo e o pacote que esta skill entrega. A skill não posta e não faz login na conta.
- Live: só se a config disser que faz. Se não faz, o foco é 100% nos vídeos e a skill não sugere live.
- Metas: use a escada de metas da config (ex.: comissão por semana) só para planejar volume e escolha de produto. Nunca prometa resultado.

## 2. A modelo (identidade fixa, nunca muda)

- **Referência única:** a foto indicada na config. Corpo e rosto 1:1 com ela, do primeiro ao último quadro de todo vídeo. Se a referência mudou ou não bate, **pare e pergunte**. Nunca gere com outro corpo ou outro rosto.
- **Cenário:** o da foto de referência (ex.: o quarto dela, com espelho, guarda-roupa, cama). Não é estúdio. Mudar o cenário só se a pessoa pedir.
- **Conceito:** ela no provador de casa, mostrando a peça pra uma amiga. Nunca clima de propaganda ou estúdio.
- **Celular:** o mesmo modelo, cor e capa da referência, **sempre na mesma mão** da foto de referência.
- **Acessórios e cabelo:** idênticos em todos os quadros (brincos, pulseiras, anéis, colar, penteado), exatamente como na referência.
- **Pele real**, com poros e textura, nunca pele de plástico. Mãos, dedos, anéis e unhas sem deformação.
- **Luz de casa:** luz ambiente de quarto, um pouco mais escura, tom amarelado e quente, sombras suaves, sem cara de estúdio. Para conferir, compare o quadro novo lado a lado com um quadro já aprovado da própria conta (campo `frame_aprovado` da config): luz e cor têm que bater.
- **Corpo constante:** o corpo do vídeo é o da referência. Compare quadril, cintura, busto e coxa em relação à altura da cabeça, no começo e no meio do vídeo e contra a referência. Afinou, engordou ou mudou a proporção = reprovado, refazer.

## 3. Método obrigatório (o único que funciona)

1. Pegar a **foto real do anúncio**, da variação exata que vai ser vendida (cor, modelo, tamanho do kit).
2. Descrever a peça com as palavras do próprio anúncio (tecido, cor, corte, detalhes, quantidade de peças).
3. **Editar a foto de referência da modelo trocando só a roupa ou o produto.** Nunca gerar uma mulher nova "parecida".
4. Comparar a foto editada com a referência lado a lado (corpo, rosto, acessórios, cenário, celular, mão). Desviou = refazer a edição.
5. Animar a foto editada (imagem para vídeo).
6. Limpar os metadados do vídeo (`python ferramentas/limpa_video.py video.mp4`) e conferir quadro a quadro antes de entregar.

Quando a pessoa mandar um vídeo pronto para conferir, **primeiro limpe os metadados e devolva o arquivo limpo**, depois analise.

## 4. Regras absolutas do produto

- A peça do vídeo é copiada da **foto exata da variação** do anúncio, descrita antes com as palavras do anúncio.
- Se o anúncio mostra outra peça junto, ela tem que ser igual à do anúncio. Se só uma peça é vendida, deixar claro qual é a peça do carrinho.
- **Nunca logo:** a peça do vídeo é sempre lisa, sem marca, mesmo que o produto real tenha logo. Não descrever logo nem marca no prompt.
- A peça que **não** é o produto (ex.: a calça quando se vende a blusa) é neutra e discreta, nunca parecendo um segundo produto à venda.
- **Estilo:** a modelo sempre na melhor versão: bonita, arrumada, roupa bem ajustada ao corpo. A peça complementar monta um look no mesmo nível.
- Kit com várias peças: mostrar que é kit (ex.: as peças dobradas na cama ou trocar de cor entre cortes, se o gerador permitir sem mudar o corpo).

## 5. Estrutura do vídeo: funil AIDA em 8 segundos

- **Duração padrão:** 8 segundos. Vídeo **mudo**, velocidade real (nunca câmera lenta).
- **A, Atenção (0 a 1,5 s):** gancho imediato. Ela já entra mostrando a peça, com o **flash forte** do celular estourando (clarão branco cobrindo parte do rosto do lado do celular). Flash fraco = reprovado.
- **I, Interesse (1,5 a 4 s):** 2 ou 3 movimentos naturais mostrando a peça (caimento, detalhe, virar de lado).
- **D, Desejo (4 a 6,5 s):** o benefício da peça no corpo dela e um gatilho (a dor que a peça resolve).
- **A, Ação (6,5 a 8 s):** CTA final: ela aponta na diagonal **para baixo e para a esquerda**, onde o aplicativo mostra o card do produto, com a mão na altura do quadril e **visível**.
- Gancho e CTA **nunca repetem** os do vídeo anterior.
- **Proibido:** mão na barriga (use mão no quadril ou deslizando pela lateral da peça); cabelo borrado (movimento do cabelo lento ou parado; borrou = reprovado).

Modelos de prompt em `referencias/prompts.md`.

## 6. O pacote de venda (entrega de cada vídeo)

O vídeo vai sempre **limpo**, sem texto ou legenda queimados: quem coloca o texto é a pessoa, no aplicativo.

Entregue **cada item num bloco de código separado, só com o texto, sem rótulo e sem dois-pontos**, nesta ordem:

1. Prompt da imagem, em inglês, com os detalhes do produto.
2. Prompt do vídeo, em inglês.
3. Frase do vídeo: 1 frase curta e coloquial, com dor e solução, cerca de 6 palavras. É o gancho de curiosidade: tem que dar vontade de ir buscar o produto sem entregar tudo. Frase fraca = refazer.
4. Botão / CTA: MAIÚSCULAS, 1 a 3 palavras, sem emoji (ex.: QUERO A MINHA, VER OFERTA, CORRE AQUI). Sempre diferente do anterior.
5. Nome do link do carrinho: nome curto da peça + OFERTA, menos de 20 caracteres, sem "+" e sem "-" (ex.: KIT REGATA OFERTA).
6. Título + hashtags juntos no mesmo bloco: título pensado em busca (o nome que as pessoas digitam para achar o produto) e **no máximo 5 hashtags**, pesquisadas e específicas do produto, nada genérico que não traz busca. Esse bloco vai **colado na descrição da postagem, sempre** (vídeo sem descrição fica invisível na busca). Variar título e hashtags a cada vídeo.
7. Música sugerida: da biblioteca de sons comerciais do aplicativo (os que podem ser usados em conteúdo de venda).

Fechamento (texto normal, fora de bloco): 1 linha dizendo o gancho, o CTA e os gatilhos usados (AIDA + 1 ou 2 gatilhos por vídeo, ex.: dor resolvida, prova visual, escassez real do anúncio).

**Prompts de imagem e vídeo:** sempre em inglês e **sem proporção, formato ou resolução** (nada de 9:16, vertical, 1080x1920): a pessoa escolhe isso na ferramenta.

Exemplo completo em `referencias/exemplo-pacote.md`.

## 7. Regras de texto

- Português coloquial do Brasil. **Sem travessão.**
- Palavras proibidas: "descubra", "eleve seu estilo", "imperdível", "não perca", "transforme seu look", "peça versátil".
- Nunca escrever a palavra "TikTok" no texto do vídeo ou da descrição. Nunca citar outras lojas ou marketplaces, grupos ou "link na bio".
- **Nunca inventar** preço, desconto, estoque, número de vendas ou avaliações. Só use o que está no anúncio. Preço em texto de venda só se estiver no anúncio **e** a pessoa aprovar.
- **Modelo de IA não tem experiência pessoal:** nada de "eu usei e amei", "comprei e não tiro mais". Fale da peça e do que ela faz, não de uma vivência que não existiu.
- Variar sempre: gancho, CTA, botão, título e hashtags nunca iguais aos do vídeo anterior. Guarde os últimos usados em `historico.md` (pessoal, fora do git) para não repetir.

## 8. Escolha dos produtos

- Priorizar os **mais vendidos** do TikTok Shop Brasil, acompanhando rankings de produtos (ferramentas de análise de vendas do TikTok Shop).
- Padrão que costuma girar em moda feminina: kits de peças básicas (regata, baby tee, blusa), pantalona, peça que modela o corpo. Faixa de preço observada que gira bem: produtos baratos, de impulso. Confirme sempre no ranking do momento, porque muda.
- Prefira produto com boa avaliação real, muitas vendas e poucos criadores concorrendo.
- Conferir se o produto está na vitrine da conta. Se não estiver, avise a pessoa com o nome exato e o link do produto (adicionar na vitrine é só no aplicativo dela).

Detalhes em `referencias/produtos.md`.

## 9. Postagem e cadência

- A pessoa posta pelo aplicativo: sobe o vídeo, cola título + hashtags na descrição, adiciona o produto da vitrine e publica. (Rascunho não passa de um aparelho para outro, e login de fora pode travar conta nova ou restrita: por isso quem posta é ela.)
- **Rótulo de IA:** quando a modelo é avatar de IA com aparência real, ligar o rótulo de conteúdo gerado por IA ao postar, como a política da plataforma pede. Isso protege a conta.
- **Sem rajada:** nunca postar vários vídeos no mesmo dia e sumir. Constância ganha de volume.
- **Conta restrita ou nova:** respeitar o limite de vídeos da config (`limite_videos`), espaçados ao longo da semana. Enquanto não tiver carrinho no vídeo, a divulgação é pela vitrine.
- Quando a restrição acabar: confirmar o limite real no aplicativo e ajustar o ritmo na config.

## 10. Zona segura (qualquer texto em imagem)

O vídeo vai sem texto, mas quando a pessoa pedir capa, story ou post com texto:

- Nada de texto na coluna da direita (ícones de curtir, comentar, compartilhar) nem na faixa de baixo (descrição, card do produto, botão).
- Texto de cima começa a pelo menos **20% do topo** (abaixo do nome do perfil e da barra de progresso) e o texto de baixo termina por volta de **80 a 88% da altura**.
- **Capa:** o perfil corta a capa em 3:4, então mantenha rosto, produto e todo o texto no centro: 15% de cima e de baixo só com fundo, título começando perto de 22% do topo.
- Quebre o texto em linhas curtas. Frase de curiosidade, sem entregar tudo.

## 11. Conferência dupla (obrigatória)

- **Antes de gerar:** reler as seções 2, 4 e 5.
- **Antes de entregar:** conferir quadro a quadro contra a referência e contra o anúncio (peça em tela cheia), com a lista de `referencias/checklist.md`.
- Qualquer item reprovado = **refazer**. Nunca entregar "quase igual".

## 12. Quando achar um erro na skill

Esta skill é usada por várias pessoas. Toda correção entra como **regra geral**, nunca específica de um vídeo, produto ou modelo. Atualize o `SKILL.md` ou a referência certa, suba a `VERSAO` (ano.mês.dia.número) e anote no `CHANGELOG.md`.
