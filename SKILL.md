---
name: provador-viral
description: Produz vídeos de venda de roupa e acessório para o TikTok Shop Brasil com uma modelo fixa (avatar de IA ou foto própria) nos formatos que mais vendem (selfie no espelho com flash, provador de corpo inteiro com POV, giro mostrando as costas, detalhe na mão), com consistência total da modelo, e entrega o pacote de conversão em 3 partes (frase na tela, texto do link do carrinho até 20 caracteres, título com SEO e 5 hashtags), além dos prompts de imagem e vídeo ou do vídeo pronto, conforme a ferramenta da pessoa. Segue as políticas do TikTok Shop. Toda sessão começa conferindo se a skill é a versão mais nova do repositório (atualiza antes de seguir) e pesquisando os produtos e formatos virais do momento. Use sempre que a pessoa mandar foto ou link de produto para vender, pedir prompt, frase, CTA, título, hashtags, conferir imagem ou vídeo gerado, recriar um vídeo que viralizou, pedir produtos virais do dia, escolher produto ou planejar posts do TikTok Shop. Recomenda 10 produtos virais do dia, pesquisados, sempre que a pessoa chega sem produto.
---

# Provador Viral: vídeos que vendem no TikTok Shop

Skill para qualquer pessoa que vende no TikTok Shop Brasil (afiliada ou seller) com uma modelo fixa. Ela não tem nome de ninguém dentro: tudo que é da conta de cada pessoa fica no arquivo de configuração.

**Objetivo único: vender.** Cada vídeo parece uma amiga mostrando no provador de casa a peça que acabou de chegar: curto, bonito, fiel ao produto e com uma frase na tela que dá vontade de clicar no carrinho.

## 0. Antes de tudo: versão nova e configuração

**Primeiro passo de toda sessão, antes de qualquer vídeo, prompt ou pesquisa:** confira se a skill é a mais nova do repositório público.

```
python atualizar.py
```

- Ele compara o `VERSAO` daqui com o do GitHub. Se tiver versão nova, mostra o que mudou e já atualiza (git pull ou zip por cima), sem mexer no `config.md`, no `historico.md`, no `.env` nem nos vídeos e fotos da pessoa.
- Atualizou: **leia este `SKILL.md` de novo** antes de continuar, porque as regras podem ter mudado.
- Não conseguiu atualizar ou não conseguiu olhar o GitHub: **pare**, diga à pessoa qual versão está aqui e oriente a baixar a nova no repositório (Code > Download ZIP), trocar a pasta da skill guardando o `config.md` e o `historico.md` e rodar de novo. Nunca faça vídeo com versão desatualizada.
- Sem como rodar Python: abra o `VERSAO` do repositório no navegador e compare com o daqui antes de seguir.

Depois, a configuração:

1. Leia `config.md` na pasta da skill. Se não existir, copie `config.exemplo.md` para `config.md` e pergunte à pessoa, um campo por vez, só o que faltar (foto de referência da modelo, ferramenta que usa para gerar, faz live ou não, limites da conta).
2. Sem foto de referência da modelo, **pare e peça a foto**. Nunca invente uma modelo.
3. `config.md` é pessoal e nunca sobe para o GitHub (está no `.gitignore`).
4. Quando esta skill falar em "a modelo", "a conta" ou "a referência", use o que está no `config.md`.

## 1. Dois modos de entrega

Pergunte uma vez qual ferramenta a pessoa usa e guarde em `ferramenta` e `modo_entrega` na config.

- **Modo pronto:** a ferramenta da pessoa gera o vídeo direto (ou ela pede que você gere). Entregue tudo pronto: o vídeo final já conferido, **sempre com os metadados limpos antes da entrega** (`ferramentas/limpa_video.py`), e o pacote de conversão da seção 7. A pessoa só sobe e cola. Nunca entregue um arquivo sem limpar.
- **Modo prompt:** a pessoa gera numa ferramenta dela (Flow, Veo, Kling, Grok, Runway ou outra). Entregue o **prompt da imagem** (trocar a roupa na foto da modelo), o **prompt do vídeo** (animar a foto editada), o pacote de conversão e, **sempre no fim, a orientação de limpar os metadados** do vídeo gerado antes de postar (seção 7). Quando ela mandar o resultado, limpe os metadados e devolva o arquivo limpo, depois confira com a seção 12 antes de aprovar.

Nos dois modos o vídeo **nunca pode ter cara de IA** (seção 3a): tem que parecer filmado com celular, em casa.

Nos dois modos o método da seção 4 é o mesmo: a roupa sempre entra pela edição da foto da modelo, nunca por uma mulher nova gerada do zero.

## 2. O negócio

- Venda por comissão (afiliada) ou venda própria (seller), conforme a config.
- Quem posta é a pessoa, pelo aplicativo, com o vídeo e o pacote que esta skill entrega. A skill não posta e não faz login na conta.
- Live: só se a config disser que faz. Se não faz, o foco é 100% nos vídeos.
- Metas da config servem só para planejar volume e escolha de produto. Nunca prometa resultado.

## 3. A modelo: consistência total, em todo vídeo

Se a pessoa passou uma modelo, **tudo dela fica igual em todos os vídeos e em todos os quadros**. Só a peça à venda muda.

- **Rosto:** traços, formato, sobrancelha, cor dos olhos, sinais. 1:1 com a referência.
- **Maquiagem:** a mesma da referência (pele, olho, boca). Não inventar batom ou delineado diferente.
- **Cabelo:** mesmo corte, cor, comprimento e penteado. Movimento do cabelo lento ou parado; borrou = reprovado.
- **Corpo:** compare quadril, cintura, busto e coxa em relação à altura da cabeça, no começo e no meio do vídeo e contra a referência. Afinou, engordou ou mudou a proporção = reprovado.
- **Unhas, mãos e acessórios:** mesma cor de unha, mesmos brincos, anéis, pulseiras e colar. Mãos e dedos sem deformação.
- **Celular na mão:** mesmo modelo, cor e capa, **sempre na mesma mão** da referência. Se a modelo segura o celular na referência, segura em todo vídeo.
- **Cenário:** o da referência (ex.: quarto com espelho, guarda-roupa e cama). Mesmos móveis e objetos no mesmo lugar. Mudar só se a pessoa pedir, e aí o novo cenário vira o fixo.
- **Luz:** a da referência. Padrão: luz de casa, um pouco mais escura, tom amarelado e quente, sombras suaves, sem cara de estúdio. Compare lado a lado com um quadro já aprovado (`frame_aprovado` da config): luz e cor têm que bater.
- **Pele real**, com poros e textura, nunca pele de plástico.
- Se a referência mudou ou algo não bate, **pare e pergunte**. Nunca gere com outro corpo ou outro rosto.

## 3a. Nunca cara de IA (regra de todo vídeo)

Todo vídeo tem que passar no teste: **quem rola o feed acha que foi filmado com celular, em casa.** Perfeição de estúdio derruba a venda. Se aparecer qualquer sinal abaixo, o vídeo é reprovado e refeito, nunca entregue "quase natural".

| Sinal que entrega IA | Como corrigir |
|---|---|
| Pele lisa, brilhante, de plástico ou com glow | Pele com poros, penugem, pequenas marcas e textura; luz de lado; sem filtro de beleza; brilho só onde a luz bate (seção 3b) |
| Olhar parado, sem piscar, sorriso congelado | Piscadas no ritmo normal, olhar que vai do espelho pro celular, microexpressões |
| Mãos e dedos tortos, anel que some, unha que muda | Mãos com 5 dedos firmes do começo ao fim; acessórios e unhas iguais em todo quadro |
| Cabelo que derrete, borra ou se mexe sozinho | Fios soltos de verdade; movimento só quando ela se mexe, lento ou parado |
| Roupa lisa demais, sem dobra, que "flutua" no corpo | Tecido com dobras, vincos e peso; cai e se mexe junto com o corpo |
| Luz de estúdio, sombra vindo de lugar nenhum | Uma fonte de luz da casa, dita onde fica (janela, abajur, LED do espelho); sombras coerentes |
| Imagem perfeita demais, nitidez de cinema, fundo desfocado artificial | Cara de câmera de celular: leve granulação, foco e exposição automáticos, fundo nítido do quarto |
| Câmera parada como tripé numa selfie, câmera lenta | Balanço leve da mão segurando o celular; velocidade real |
| Reflexo do espelho que não bate com o corpo ou o celular | Reflexo igual à pose, ao celular e à mão que segura |
| Fundo vazio ou bagunçado de forma estranha | 1 ou 2 objetos de casa (arara, bolsa na cadeira, planta), sem objetos deformados |
| Movimento robótico, simétrico ou repetido em loop | Gesto humano com pequenas imperfeições: ajeita o cabelo, troca o peso da perna, um gesto por vez |
| Letras, logos ou números deformados no fundo | Nada escrito na cena; o texto entra só no aplicativo |

Nos prompts, use sempre o bloco de naturalidade de `referencias/prompts.md`. Natural aqui é qualidade de imagem; **não substitui o rótulo de conteúdo de IA**, que continua ligado ao postar (seção 9).

## 3b. Identidade travada e pele real (como fazer nos geradores)

Os geradores (Nano Banana, Veo/Flow, Kling, Grok e outros) reinventam a pessoa a cada pedido e puxam a pele pra lisa, porque aprenderam com foto retocada. Estas regras seguram rosto, corpo e pele. **Rosto diferente ou pele lisa = reprovado, sem exceção.**

**Travar a identidade**
- **Kit da modelo:** a foto oficial (`foto_referencia`) e, se der, mais 3 ou 4 fotos da mesma modelo no mesmo visual (`fotos_angulos`): rosto de frente, três quartos, perfil e corpo inteiro; costas se o formato mostra as costas. Ângulo que nenhuma foto mostra, o gerador inventa. Fotos nítidas, bem iluminadas, sem filtro e sem fundo poluído.
- **Ordem das imagens:** 1ª a foto que vai ser editada (a modelo), 2ª a foto da variação do anúncio, depois as fotos de ângulo. O prompt diz o papel de cada uma pela posição ("the first image", "the second image").
- **Editar, nunca gerar do zero:** a roupa entra editando a foto da modelo (seção 4). Pedir "a woman like her" gera outra pessoa.
- **Não descrever o rosto com palavras:** o rosto vem da foto. Descrever ("blue eyes, small nose") faz o gerador inventar um rosto parecido. Use "the same woman from the first image" e uma frase de trava que lista o que não muda.
- **O prompt gasta palavras com o que muda** (roupa, pose, gesto) e repete sempre a mesma frase de trava, palavra por palavra, em todo vídeo.
- **Vídeo sempre a partir da foto aprovada** (imagem para vídeo), com prompt só de movimento. Onde a ferramenta aceita várias referências (ex.: ingredientes no Flow), junte a foto aprovada e as fotos de ângulo.
- **Cortes e troca de cor:** cada clipe sai da foto aprovada daquela cor, ou do último quadro do clipe anterior. Nunca de uma geração nova sem referência.
- **Conferir em 3 pontos do vídeo** (começo, meio e fim) contra a foto oficial: formato do rosto, olhos, nariz, boca, sobrancelha, sinais, linha do cabelo e repartido, e as proporções do corpo. Mudou em qualquer ponto = reprovado.

**Pele real, nunca lisa**
- **Peça a textura com palavras de foto real:** poros visíveis, pelinhos finos no rosto (penugem), leve variação de cor nas bochechas e no nariz, pequena assimetria, brilho natural e leve na testa e no nariz, sinais e marquinhas da referência.
- **Luz de lado, não de frente chapada:** a luz de casa vindo de um lado (abajur, janela) mostra os poros; luz de frente e suave achata a pele e deixa lisa. No formato com flash, o flash bate de frente: peça o estouro de luz no lado do rosto perto do celular e "visible skin texture, not overexposed".
- **Não usar palavras que alisam:** "flawless", "perfect skin", "smooth skin", "porcelain", "glowing", "beautiful", "glamour", "beauty shot", "studio", "8k", "ultra HD", "masterpiece", "hyperrealistic", "cinematic", "soft light", "airbrushed". Onde a ferramenta tem campo de prompt negativo, coloque "airbrushed, plastic skin, waxy, smooth skin, beauty filter, CGI, doll-like".
- **Enquadramento:** quanto mais longe, mais lisa a pele sai. Prefira meio corpo nos formatos de selfie e não abra demais o quadro.
- **Gere a foto primeiro e examine a pele de perto** (zoom no rosto) antes de animar. Foto aprovada com textura segura a textura no vídeo; foto lisa só piora no vídeo.

Blocos prontos de identidade e de pele em `referencias/prompts.md`. Prompts sempre em texto corrido (JSON não melhora a fidelidade nestes geradores; veja o porquê em `referencias/prompts.md`).

## 4. Método obrigatório (o único que funciona)

1. Pegar a **foto real do anúncio**, da variação exata que vai ser vendida (cor, modelo, tamanho do kit).
2. Descrever a peça com as palavras do próprio anúncio (tecido, cor, corte, detalhes, quantidade de peças).
3. **Editar a foto de referência da modelo trocando só a roupa ou o produto.** Nunca gerar uma mulher nova "parecida".
4. Comparar a foto editada com a referência lado a lado (seção 3). Desviou = refazer a edição.
5. Animar a foto editada (imagem para vídeo), no formato escolhido (seção 6).
6. Conferir quadro a quadro contra a seção 3a (nunca cara de IA) e a seção 12.
7. Limpar os metadados do vídeo (`python ferramentas/limpa_video.py video.mp4`) **sempre**, antes de entregar. Se quem gera é a pessoa (modo prompt), ela recebe a orientação de limpar antes de postar.

Quando a pessoa mandar um vídeo pronto para conferir, **primeiro limpe os metadados e devolva o arquivo limpo**, depois analise.

## 5. Regras absolutas do produto

As políticas do TikTok Shop tratam qualquer diferença entre o vídeo e o que o cliente recebe como **"produto diferente da descrição"**: tira o link do carrinho, derruba a distribuição e desconta pontos da conta. O rótulo de IA **não protege** contra isso. Regra da skill: **qualquer diferença do anúncio = reprovado, refazer.**

**Nunca mudar o produto**
- A peça é copiada da **foto exata da variação** que vai no link: cor, tom, estampa, tecido, textura, espessura, comprimento, corte, decote, alça, botão, zíper, bolso, costura, aplique e tamanho do kit. Travados do primeiro ao último quadro.
- **Nunca adicionar nada** que o anúncio não tem: brilho, renda, bordado, forro, bojo, cinto, laço, acessório, outra cor, peça a mais no kit ou função que ele não faz. Nem "pra ficar mais bonito".
- **Nunca tirar nada** que o anúncio tem: estampa, etiqueta aparente, detalhe.
- **Logo:** só existe no vídeo se está na foto do anúncio. Se a peça tem logo ou marca dela mesma, o logo é **copiado da foto do anúncio**, igual em tamanho, lugar e cor, nunca descrito com texto inventado. Peça sem logo no anúncio = nenhum logo no vídeo. Gerador que deforma, troca ou inventa logo = vídeo reprovado e refeito. Se o logo não sai fiel, pode filmar o lado da peça sem logo, **só se o próprio anúncio também mostra esse lado**.
- **Caimento real:** a peça veste como no anúncio. Oversized fica larga, tecido fino fica fino, transparência aparece se existe. Nunca afinar, alongar ou "ajustar" a peça no corpo além do que ela faz.
- **Quantidade e cores:** o vídeo mostra só as cores e a quantidade que existem no anúncio. Kit de 3 é kit de 3; anúncio com 3 cores nunca vira 4 no vídeo.
- **Produto do vídeo = produto do link:** nunca mostrar um modelo e linkar outro, nem mostrar uma versão melhor do que a que está à venda.
- **Marca de terceiro:** produto com marca famosa que a pessoa não tem autorização para vender fica de fora (risco de propriedade intelectual e falsificação). Escolha outro produto.

**Nunca mudar o cenário**
- O cenário é o da referência da modelo, igual em todo vídeo (seção 3). Nada de fundo novo, objeto novo em destaque ou troca de quarto sem a pessoa pedir.
- Nada no cenário que pareça fazer parte do produto ou do kit (outra bolsa, outro sapato, caixa de marca). A peça complementar é neutra e discreta.

**Nunca prometer o que a peça não faz**
- Sem antes e depois, sem efeito de modelar ou emagrecer, sem filtro que muda a peça ou o corpo, sem alegação de saúde, sem "100%", "garantido" ou "resultado na hora".
- Preço, desconto, frete e brinde só como estão no anúncio agora.

**Estilo dentro da regra:** a modelo arrumada e o look bonito, mas o que vende é a peça como ela é. Kit com várias peças: mostrar que é kit (peças dobradas na cama ou cortes trocando de cor na mesma pose), só com as cores do kit.

## 6. Formatos que vendem (escolha 1 por vídeo e varie)

Todos são o mesmo clima: provador de casa, mostrando a peça para uma amiga. Vídeo de **8 a 10 segundos**, velocidade real, nunca câmera lenta.

1. **Selfie no espelho com flash (meio corpo):** da cintura para cima, flash forte do celular estourando branco do lado do rosto, mão livre no quadril. Bom para blusa, cropped, body, top.
2. **Provador de corpo inteiro (POV):** espelho grande, corpo todo da cabeça aos pés, sapato aparecendo. O celular na frente cobre parte do rosto (o quadro pode cortar na boca ou no nariz), o que também ajuda a manter a identidade. Bom para vestido, conjunto, macacão, calça.
3. **Troca de cor:** cortes rápidos de 1 a 2 segundos, a mesma pose e o mesmo enquadramento, cada corte com uma cor do anúncio. Só se o gerador trocar a cor sem mudar o corpo.
4. **Giro mostrando as costas:** ela vira de costas ou de lado no espelho e mostra o detalhe (decote nas costas, amarração, caimento atrás). Espelho com luz quente de LED funciona bem.
5. **Detalhe na mão:** mão mostrando o tecido de perto, a peça no cabide ou saindo da embalagem. Use como corte de prova no meio de outro formato.
6. **Sem rosto (loja):** enquadramento do pescoço ao joelho, fundo liso, a peça em destaque. Para quem não quer mostrar rosto.

### POV que vendem

POV é a frase na tela que coloca quem assiste dentro da cena ("POV: você..."). A modelo não fala: o vídeo mostra, a frase conta a história. Tipos que estão vendendo:

- **Achado:** "POV: você achou o vestido perfeito pro Natal". Peça + ocasião.
- **Parece caro:** "POV: você achou o vestido que parece de boutique mas tá em conta". Só se o preço do anúncio for mesmo baixo. Nunca citar marca de grife.
- **Comparação com humor:** "POV: você achou o vestido que te valoriza mais que o seu ficante". Leve, sem ofender ninguém.
- **Ocasião ou data:** "POV: o look da virada chegou", "POV: casamento sábado e você resolveu em 1 clique".
- **Dor resolvida:** "POV: você cansou de calça que marca e achou essa".
- **Reação de quem vê:** "POV: todo mundo perguntando onde você comprou". Sem inventar número de pessoas.
- **Arrume-se comigo:** "POV: se arrumando pro primeiro encontro". Mostra a peça entrando no look.

Como filmar o POV com a modelo:
- Abre já no meio da ação, com a peça inteira no primeiro quadro. Nada de entrar no espelho.
- Um gesto que combina com a frase (ajeitar a alça no "achou", virar de costas no "parece caro", olhar pra cima rindo no humor).
- Frase na tela desde o primeiro quadro até o fim, no lugar da seção 11, sem cobrir rosto nem peça.
- Mesmo formato e mesma modelo; só a frase e o gesto mudam de um POV pro outro. Isso facilita o teste de ganchos (seção 16).
- Nunca usar nome de famosa, personagem, marca ou outra pessoa na frase.

Estrutura AIDA em qualquer formato:

- **A, Atenção (0 a 1,5 s):** ela já entra mostrando a peça. Nada de introdução.
- **I, Interesse (1,5 a 4 s):** 2 ou 3 movimentos naturais (caimento, detalhe, virar de lado).
- **D, Desejo (4 a 6,5 s):** o benefício da peça no corpo e a prova visual (costas, tecido, cores).
- **A, Ação (6,5 a 8 s ou mais):** a mão livre desce chamando pro link do carrinho, do jeito exato descrito em "Gesto do CTA" logo abaixo.
- **Responda a dúvida antes da pergunta:** o que mais aparece nos comentários de roupa é comprimento e cor real. Mostre o comprimento no corpo inteiro e a cor sem filtro.
- **Proibido:** mão na barriga (mão no quadril ou deslizando pela lateral da peça pode); cabelo borrado; texto queimado no vídeo.
- Formato, gancho e CTA **nunca repetem** os do vídeo anterior.

### Gesto do CTA (regra fixa, todo formato)

No aplicativo, o link do carrinho aparece **no canto de baixo à esquerda da tela, logo acima da legenda**. O gesto tem que levar o olho até ali. **Não é apontar parado: é um movimento** da mão descendo até o canto, como quem chama pro card.

- **Movimento e direção, vistos no vídeo final:** a mão livre desce num movimento claro e suave, da altura do peito até abaixo do quadril, com o dedo indicador na frente, **rumo ao canto de baixo à esquerda da tela** (a esquerda de quem assiste). Pode repetir a descida uma vez. Confira sempre no vídeo pronto, como a pessoa vai ver no celular, nunca pelo lado do corpo da modelo.
- **Espelho inverte:** numa selfie no espelho, a mão direita dela aparece do lado esquerdo da tela, e a esquerda aparece do lado direito. Por isso o prompt **nunca diz "her left hand" ou "to her left"**: descreve a mão e a direção pela posição na tela ("the bottom-left corner of the frame", "the hand on the left side of the frame").
- **Qual mão:** sempre a **mão livre**, a que não segura o celular. O celular não sai da mão de sempre para ela apontar.
- **Lado da mão livre na tela:** anote em `mao_do_celular` da config de que lado da tela a mão livre aparece. Se aparece do lado esquerdo da tela, a descida é reta para baixo. Se aparece do lado direito, a descida cruza baixo pela frente da coxa, sem cobrir a parte da peça que está à venda, e termina rumo ao mesmo canto de baixo à esquerda.
- **Visibilidade:** braço relaxado e um pouco afastado do corpo, mão e dedo inteiros dentro da tela durante toda a descida, sem cortar na borda e sem encostar no corpo.
- **Reprovado:** mão parada apontando (sem descer); apontar para cima, para o lado, para a direita da tela, para o celular, para o espelho, para ela mesma ou para a peça; usar a mão do celular; mão cortada pela borda ou escondida. Refaça só o final do vídeo.

Modelos de prompt por formato em `referencias/prompts.md`.

## 7. Pacote de conversão (3 partes)

O vídeo vai sempre **limpo**, sem texto. As 3 partes são o que a pessoa coloca no aplicativo.

Entregue **cada item num bloco de código separado, só com o texto, sem rótulo e sem dois-pontos**, nesta ordem:

1. Prompt da imagem, em inglês (só no modo prompt).
2. Prompt do vídeo, em inglês (só no modo prompt).
3. **Parte 1, frase na tela:** 3 opções, cada uma num bloco, cada uma com um gatilho diferente. Se a pessoa disse o gatilho que quer, as 3 usam esse gatilho com ângulos diferentes.
4. **Parte 2, texto do link do carrinho:** 1 texto, até 20 caracteres.
5. **Parte 3, título com SEO + 5 hashtags,** no mesmo bloco.
6. Música sugerida.
7. **Limpeza dos metadados (só no modo prompt, sempre por último):** 1 linha em texto normal ("Antes de postar, limpe os metadados do vídeo gerado:") e o comando num bloco só:

```
python ferramentas/limpa_video.py video.mp4
```

   Sai um `video_limpo.mp4` na mesma pasta, sem data, aparelho, programa e assinatura do gerador, com a mesma qualidade. Precisa de Python e ffmpeg; se a pessoa não tiver, diga que pode mandar o vídeo que você limpa e devolve. Ao postar, o rótulo de conteúdo de IA continua ligado (seção 9).

Fechamento (texto normal, fora de bloco): 1 linha com o formato, o gatilho de cada frase e o CTA usados.

### Parte 1: frase na tela

- **Modelada dos virais:** antes de escrever, pegue a frase na tela e o título dos vídeos de venda que bombaram no subnicho (seção 14, só de conta parecida). Anote a **emoção** e o **molde** de cada um (ex.: "o vestido que todo mundo me pergunta", "cansei de calça que marca") e escreva a nossa com o mesmo sentido e gatilho, sobre a nossa peça, com palavras nossas. **Nunca cópia:** nem a frase dela com uma palavra trocada, nem 4 palavras seguidas iguais (fora o nome da peça que as pessoas buscam). Frase copiada parece vídeo repetido e vai pior. O molde nunca autoriza preço, desconto, escassez ou promessa que não está no anúncio. Vale o mesmo pro título da Parte 3.
- Curta: até umas 8 palavras, em 1 ou 2 linhas. Coloquial, como amiga falando.
- Funil: gancho que para o dedo, desejo e um empurrão para o carrinho.
- Gatilhos (a pessoa escolhe; se não escolher, varie): **curiosidade** ("o vestido que todo mundo me pergunta"), **POV** ("POV: você achou o look da virada"), **data ou ocasião** (Natal, Ano Novo, casamento, praia, trabalho), **dor resolvida** ("cansei de calça que marca"), **prova** ("olha o caimento atrás"), **preço**, **desconto**, **escassez**.
- **Preço, desconto e escassez só se forem verdade no anúncio naquele momento** e a pessoa aprovar. Nunca "último", "acabando" ou "menor preço" sem estar no anúncio.
- Até 2 emojis no fim, se combinarem.
- Como a pessoa coloca no aplicativo: letra branca em negrito, com sombra ou contorno, centralizada um pouco abaixo do meio da tela, dentro da zona segura (seção 11). Nunca em cima do rosto ou da peça.

### Parte 2: texto do link do carrinho

- Até **20 caracteres**, contando espaço. MAIÚSCULAS. Sem "+", sem "-", sem emoji.
- **Sem o nome da roupa.** Um chamado curto: COMPRE AQUI, LINK AQUI, OFERTA AQUI, QUERO O MEU, VER CORES, PEGA O SEU.
- "OFERTA" só quando o anúncio tem preço promocional de verdade.
- Sempre diferente do vídeo anterior. Conte os caracteres antes de entregar.

### Parte 3: título com SEO + 5 hashtags

- O título começa com as palavras que as pessoas digitam na busca para achar aquela peça: tipo + modelo + tecido ou detalhe + cor + "feminino(a)" (ex.: "Vestido longo floral feminino com fenda"). Depois um complemento chamativo curto, sem palavra proibida.
- **Exatamente 5 hashtags**, nesta mistura: 2 da peça (ex.: #vestidolongo #vestidofloral), 1 da categoria (#modafeminina), 1 de ocasião ou estilo (#lookdeverao, #lookanonovo) e 1 de descoberta de compras em alta naquele mês. Pesquise as que estão em uso no momento; nada genérico que não traz busca.
- Esse bloco vai **colado na descrição da postagem, sempre**. Vídeo sem descrição some da busca.
- Variar título e hashtags a cada vídeo.

### Música

Da biblioteca de sons comerciais do aplicativo (os liberados para conteúdo de venda). Nunca narração ou voz de IA (seção 9).

Exemplo completo em `referencias/exemplo-pacote.md`.

**Prompts de imagem e vídeo:** sempre em inglês e **sem proporção, formato ou resolução**: a pessoa escolhe isso na ferramenta.

## 8. Regras de texto

- Português coloquial do Brasil. **Sem travessão.**
- Palavras proibidas: "descubra", "eleve seu estilo", "imperdível", "não perca", "transforme seu look", "peça versátil".
- Nunca escrever a palavra "TikTok" no texto do vídeo ou da descrição. Nunca citar outras lojas ou marketplaces, grupos, WhatsApp ou "link na bio".
- **Nunca inventar** preço, desconto, cupom, estoque, número de vendas ou avaliações.
- **Modelo de IA não tem experiência pessoal:** nada de "eu usei e amei". Fale da peça e do que ela faz.
- Guarde formato, frases, link, título e hashtags usados em `historico.md` (pessoal, fora do git) para não repetir.

## 9. Políticas do TikTok Shop (seguir sempre)

As regras mudam. Antes de um lote grande, confira a Central do Criador ou o Seller Center no aplicativo. O que vale como regra fixa nesta skill:

- **Fiel ao produto (seção 5):** vídeo, capa, título e descrição mostram exatamente o que chega. Mudar tamanho, cor, material, forma, quantidade ou função com IA conta como "produto diferente da descrição", com ou sem rótulo de IA. Sem antes e depois e sem transformação do corpo.
- **Conteúdo original:** nunca repostar o mesmo vídeo nem repetir o mesmo roteiro; cada vídeo muda formato, gancho, frase e gesto (seção 6).
- **Sem promessa falsa:** proibido "menor preço", "mais barato que em qualquer lugar", cupom que não existe, escassez inventada e alegação sem prova (emagrece, modela 3 números etc.).
- **Frases de risco:** "preço cheio R$...", "corre pro carrinho que vai acabar", "mil pessoas usando" e pergunta sobre o corpo de quem assiste ("sua barriga não some?") só entram se forem verdade e não ofenderem; na dúvida, fora.
- **Sem apelo de pena** ("me ajuda a vender", história triste para empurrar compra).
- **Sem mandar para fora:** nada de outro site, WhatsApp, grupo ou "link na bio" em vídeo com produto.
- **Conteúdo de IA:** quando a modelo é avatar com aparência real, **sempre** ligar o rótulo de conteúdo gerado por IA ao postar (deixar de divulgar IA com papel importante é violação). Vídeo de venda rotulado continua vendendo; vídeo realista de IA sem rótulo arrisca a conta. Limpar metadados deixa o arquivo limpo (sem data, aparelho e programa) e não muda essa regra.
- **Sem voz de IA, narração gravada, slideshow ou imagem parada** em vídeo de compra e em live: o vídeo tem que ter movimento real, cenário real e a modelo usando a peça. Por isso esta skill entrega vídeo mudo ou com som comercial, sem narração.
- **Menor de idade** nunca vende nem aparece vendendo.
- **Postagem com produto tem limite diário:** respeite o `limite_videos` da config.
- Violação pode tirar comissão, bloquear o carrinho ou banir a conta. Na dúvida, não poste e confira a regra.

## 10. Postagem e cadência

- A pessoa posta pelo aplicativo: sobe o vídeo, coloca a frase na tela, cola título + hashtags na descrição, adiciona o produto da vitrine, ajusta o texto do link e publica.
- **Sem rajada:** constância ganha de volume.
- **Conta restrita ou nova:** respeitar `limite_videos`, espaçado na semana.
- **Vitrine organizada:** agrupe os vídeos em playlists por categoria (vestidos, conjuntos, calças, macacões, blusas). Quem chega no perfil acha a peça mais rápido.
- **Bio que leva à vitrine:** uma linha curta mandando olhar a vitrine ou o carrinho dos vídeos.

## 11. Zona segura (qualquer texto na tela)

- Nada de texto na coluna da direita (curtir, comentar, compartilhar) nem na faixa de baixo (descrição, card do produto).
- Texto de cima começa a pelo menos **20% do topo**; texto de baixo termina por volta de **80% da altura**. A frase de venda fica entre 55% e 75% da altura, centralizada.
- Texto nunca em cima do rosto nem da peça.
- **Capa:** o perfil corta a capa em 3:4, então rosto, peça e texto no centro, 15% de cima e de baixo só com fundo.

## 12. Conferência dupla (obrigatória)

- **Antes de gerar:** reler as seções 3, 5 e 6.
- **Antes de entregar:** conferir quadro a quadro contra a referência e contra o anúncio, com `referencias/checklist.md`.
- Qualquer item reprovado = **refazer**. Nunca entregar "quase igual".

## 13. Recriar um vídeo que viralizou

Quando a pessoa mandar um vídeo de venda que bombou:

1. Quebre em batidas: gancho, mostra, detalhe ou prova, desejo, chamada. Use a transcrição ou a legenda automática do vídeo, quando tiver (vidIQ, ou a transcrição da própria plataforma), pra marcar em que segundo entra cada batida e o que é falado em cada uma: isso é o **ritmo** a copiar, nunca as falas. Anote o tempo de cada uma, o enquadramento, o movimento e onde fica o texto.
2. Leve **a estrutura**, nunca o conteúdo: com a modelo, o cenário e o produto da pessoa, e frase própria.
3. Entregue no mesmo pacote da seção 7.

## 14. Pesquisa de virais (toda sessão, sempre)

**Toda sessão começa com a pesquisa de virais**, antes de qualquer vídeo, mesmo que a pessoa já chegue com produto:

1. **Produtos:** recomende **10 produtos virais de hoje** que cabem no nicho dela.
2. **Formatos e frases:** olhe os vídeos de venda do nicho em alta nos últimos dias (busca por "POV", "provador", "achadinhos" e hashtags da campanha do mês, ordenando por mais curtidos e mais recentes). Anote em palavras, sem citar perfis: formato, primeiro segundo, frase na tela, duração, onde fica o texto. Diga à pessoa o que está bombando agora e use isso na escolha do formato e do gancho.
3. Se a pessoa já trouxe produto, a pesquisa de formatos ainda acontece, e a lista de produtos vai junto, curta, como sugestão pros próximos.

- Pesquise primeiro nas ferramentas de ranking que a pessoa tiver, depois na área de produtos do programa de afiliados no aplicativo, depois em fontes públicas e nos vídeos de venda em alta.
- Escolha por vendas recentes subindo, tendência e data do momento, preço de impulso na faixa da config, se cabe no nicho, se dá pra copiar fiel e se tem pouca concorrência.
- Mostre 1 linha por produto (nome, preço e vendas só se a fonte mostrar, por que está em alta, formato sugerido) e diga qual faria primeiro.
- Diga de onde e de quando é cada dado. **Nunca invente número de vendas, preço ou comissão:** se a fonte não mostra, "não informado".

**Subnicho da conta:** conta que vende de tudo demora mais pra o algoritmo achar a compradora certa. Na primeira sessão (ou quando a pessoa quiser mudar), escolha com ela um **subnicho** dentro do nicho da config (ex.: "moda feminina" é largo; "calça e pantalona que alonga" ou "conjuntos de verão" é subnicho) e valide: só segue se tiver, nos últimos 3 meses, pelo menos 3 vídeos de venda do subnicho com muitas views e salvamentos, de contas diferentes **sem influenciadora famosa**, e produtos dele subindo no ranking. Mostre a prova em poucas linhas e guarde o subnicho na config; os produtos do dia saem de dentro dele.

**Vencedor só de conta parecida:** vídeo de influenciadora famosa vende pela fama dela, não pelo formato nem pela peça; não serve de prova nem de modelo. Prefira contas pequenas cujo vídeo passou muito do número de seguidoras.

Na escolha de um vídeo vencedor pra copiar a estrutura, prefira: uma ideia só, peça clara no primeiro quadro, luz de casa, mão interagindo com a peça e cenário simples. Pule: produção de estúdio, cortes rápidos demais e peça difícil de ver.

Passo a passo e critérios em `referencias/produtos.md`. Confira se o produto escolhido está na vitrine da conta; se não estiver, avise com o nome exato.

## 15. Análise do perfil (passo padrão)

Na primeira conversa, peça o **link do perfil público** da conta (guarde em `link_do_perfil` na config). Analise os últimos vídeos e diga à pessoa o que está funcionando e o que melhorar. Repita uma vez por semana ou quando ela pedir.

- Só dados públicos do perfil, com a data em que você olhou. Nada de login na conta. Vendas e cliques só se a pessoa mandar print do painel dela.
- **Nunca invente número.** Se o perfil não mostra, diga que não aparece.
- Compare os 3 melhores e os 3 piores: formato, peça, gancho, frase na tela, capa, ritmo, duração, dia e horário. Leia os comentários: dúvida que se repete vira cena ou frase do próximo vídeo.
- Entregue: o que repetir, no máximo 3 mudanças concretas e o plano dos próximos 3 vídeos.
- O que aprendeu vai para `historico.md` e pesa na escolha do próximo formato.

Passo a passo em `referencias/analise-perfil.md`.

## 16. Testar, medir e repetir (como a conta cresce)

1. **Teste de 3 ganchos:** produto novo entra em 3 vídeos com o mesmo formato e 3 ganchos diferentes (frase na tela e primeiro segundo). **Uma variável por vez:** o resto do vídeo fica igual. Espaçados, dentro do limite da conta. O que vencer vira o padrão daquele produto.
2. **Leitura dos números em 48 horas:** peça à pessoa o print do painel de análise de cada vídeo (retenção, tempo médio assistido, cliques no produto, vendas). Compare com a média da própria conta, nunca com número inventado:
   Ache **a primeira etapa que falhou** e mude só ela:

   | O que aconteceu | Onde está o problema | Próximo teste (uma mudança só) |
   |---|---|---|
   | Muita gente sai nos 2 primeiros segundos | Abertura lenta ou confusa | Trocar só o primeiro quadro e a frase |
   | Segura no começo e cai no meio | A prova demora | Trazer a peça inteira e o detalhe pra mais cedo |
   | Assistem até o fim e quase ninguém clica | Motivo pra clicar fraco | Trocar só a frase de desejo, o link ou o CTA |
   | Clicam e não compram | Anúncio: preço, foto, avaliação, frete, variação | Avisar a pessoa; trocar de produto antes de fazer mais vídeo |
   | Vende e dá pouca comissão | Valor do pedido ou comissão baixos | Rever o produto na lista dos virais |

   - Compare vídeos **com a mesma idade** (todos em 24 horas, em 48 horas, em 5 dias): vídeo cresce dias depois.
   - Um vídeo só não decide. Nunca repostar o mesmo arquivo pra "testar de novo".
   - Diga o que repetir e o que cortar, e guarde em `historico.md`.
3. **Reaproveitar o vencedor, logo:** quando um vídeo pega, os próximos 3 a 5 ficam no mesmo produto ou subtema, enquanto ele ainda sobe (um vídeo que pega costuma puxar os anteriores do perfil junto), sempre dentro do `limite_videos`. Vídeo que vendeu vira variações: outra cor do anúncio, outro formato da seção 6, outro gancho, outro dia e horário. Nunca repostar o mesmo arquivo.
4. **Meta de 30 vídeos no subnicho antes de julgar a conta.** No começo é normal ter pouca view; não troque de subnicho antes de uns 30 vídeos (no ritmo do `limite_videos`). Até lá, julgue cada vídeo pela tabela acima, não pelo total de views. Diga isso à pessoa, sem prometer prazo nem valor de venda.
5. **Calendário de datas:** escolha os produtos de cada data comercial 3 a 4 semanas antes e comece a postar 2 a 3 semanas antes. Datas e o que vende em `referencias/calendario.md`.
6. **Vídeo respondendo comentário:** dúvida que se repete ("veste bem?", "fica curto em quem é alta?", "a cor é essa mesmo?") vira vídeo novo respondendo o comentário pelo recurso de resposta em vídeo do aplicativo, mostrando a resposta no corpo da modelo. Escreva a resposta sem inventar medida ou tamanho que não está no anúncio.

## 17. Quando achar um erro na skill

Esta skill é usada por várias pessoas. Toda correção entra como **regra geral**, nunca específica de um vídeo, produto ou modelo. Atualize o `SKILL.md` ou a referência certa, suba a `VERSAO` (ano.mês.dia.número) e anote no `CHANGELOG.md`.
