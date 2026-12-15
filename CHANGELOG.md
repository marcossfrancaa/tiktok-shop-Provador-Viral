# O que mudou

A versão é a data (ano.mês.dia.número).

## 2026.12.15.2
- **Frase na tela e título modelados dos virais:** antes de escrever, pegar a frase na tela e o título dos vídeos de venda que bombaram no subnicho (só de conta parecida), anotar a emoção e o molde e escrever os nossos com o mesmo sentido e gatilho, com palavras nossas. Nunca cópia (nem 4 palavras seguidas iguais, fora o nome da peça). O molde nunca autoriza preço, desconto, escassez ou promessa fora do anúncio. Na seção 7, Parte 1.

## 2026.12.15.1
- **Subnicho da conta validado:** na primeira sessão, escolher um subnicho dentro do nicho da config e só seguir se tiver pelo menos 3 vídeos de venda dele nos últimos 3 meses, de contas diferentes sem influenciadora famosa, e produtos subindo no ranking. Os produtos do dia saem de dentro dele (seção 14 e `produtos.md`).
- **Vencedor só de conta parecida:** vídeo de influenciadora famosa vende pela fama dela e não serve de prova nem de modelo; prefira conta pequena que passou muito do número de seguidoras.
- **Transcrição do vencedor:** ao recriar um viral (seção 13), usar a transcrição ou a legenda automática pra marcar em que segundo entra cada batida; copiar o ritmo, nunca as falas.
- **Meta de 30 vídeos e seguir a onda:** não trocar de subnicho antes de uns 30 vídeos; quando um vídeo pega, os próximos 3 a 5 no mesmo produto ou subtema, dentro do `limite_videos` (seção 16).

## 2026.12.14.10
- **CTA em movimento:** não é apontar parado. A mão livre desce num movimento claro, do peito até abaixo do quadril, rumo ao canto de baixo à esquerda da tela, chamando pro card do carrinho. Mão parada apontando = reprovado. Trecho fixo dos prompts de vídeo atualizado.
- **Logo:** só se está na foto do anúncio, copiado da foto (nunca descrito com texto), igual em tamanho, lugar e cor. Logo deformado ou inventado = reprovado; lado da peça sem logo só se o anúncio também mostra esse lado.

## 2026.12.14.9
- **Regras absolutas do produto** reescritas com base nas políticas do TikTok Shop (produto diferente da descrição): nunca mudar, adicionar ou tirar nada da peça, caimento real, só as cores e a quantidade do anúncio, produto do vídeo igual ao do link, sem marca de terceiro sem autorização. O rótulo de IA não protege contra produto diferente.
- Corrigido: a regra antiga mandava tirar logo da peça; agora a peça aparece igual ao anúncio (nunca inventar nem tirar logo ou estampa).
- **Cenário fixo:** nada de fundo ou objeto novo, nada no cenário que pareça parte do produto.
- Trava do produto e do cenário em inglês pra todo prompt; checklist com 9 conferências do produto (qualquer diferença = reprovado); conteúdo original e divulgação de IA nas políticas.
- Prompts seguem em texto corrido: JSON não melhora a fidelidade nesses geradores e gasta caracteres; a skill usa uma ficha interna em ordem fixa antes de escrever.

## 2026.12.14.8
- Seção nova **Identidade travada e pele real**: kit da modelo com fotos de ângulo, ordem das imagens, editar em vez de gerar, não descrever o rosto com palavras, vídeo sempre a partir da foto aprovada, conferência em 3 pontos do vídeo.
- Pele real: textura com poros, penugem e variação de cor, luz de lado, lista de palavras que alisam a pele e nunca entram, prompt negativo pronto, examinar a pele de perto antes de animar.
- Blocos fixos de identidade e de pele real em `referencias/prompts.md`; checklist reprova rosto diferente e pele lisa; config ganhou `fotos_angulos`.

## 2026.12.14.7
- **Gesto do CTA corrigido:** a modelo aponta com a mão livre, para baixo, rumo ao canto de baixo à esquerda da tela, onde o aplicativo mostra o link do carrinho. A direção é conferida no vídeo final, e o prompt descreve tudo pela posição na tela, porque o espelho inverte os lados.
- Trecho fixo do CTA em inglês pra todo prompt de vídeo, regra pra quando a mão livre fica do lado direito da tela, e conferência no checklist (apontou pra outro lado = reprovado).

## 2026.12.14.6
- **Sempre a versão mais nova:** `atualizar.py` roda no começo de toda sessão, compara o VERSAO com o do repositório, atualiza sozinho sem mexer em config.md, historico.md, .env e mídia, e manda parar e atualizar à mão quando não consegue.
- Seção nova **Nunca cara de IA**: teste do "filmado com celular em casa", tabela com 12 sinais que entregam IA e como corrigir, e conferência própria no checklist.
- **Bloco de naturalidade** em inglês pra colar no fim de todo prompt de imagem e de vídeo.
- Metadados: no modo pronto, sempre limpos antes de entregar; no modo prompt, a entrega sempre termina com o comando de limpeza.
- Rótulo de conteúdo de IA ligado ao postar continua obrigatório quando a modelo é avatar realista.

## 2026.12.14.5
- Pesquisa de virais em **toda sessão**: produtos e formatos em alta antes de qualquer vídeo, mesmo quando a pessoa já traz o produto.
- POV mais fundo: 7 tipos de POV que vendem e como filmar com a modelo.
- Leitura dos números pela primeira etapa que falhou, uma variável por vez e comparação na mesma idade.
- Truques contra cara de IA e contra bloqueio de palavra nos geradores; frases de risco nas políticas; como escolher um vídeo vencedor pra copiar a estrutura.

## 2026.12.14.4
- Passo padrão novo: análise do perfil público da pessoa (melhores e piores vídeos, gancho, capa, ritmo, comentários), só com dados públicos e sem inventar número. Config ganhou `link_do_perfil`.
- Nova seção de crescimento: teste de 3 ganchos por produto, leitura dos números em 48 horas, variações do vídeo vencedor, calendário de datas comerciais e vídeos respondendo comentários.
- Novos: `referencias/analise-perfil.md` e `referencias/calendario.md`.

## 2026.12.14.3
- Passo padrão novo: pesquisar e recomendar 10 produtos virais do dia que cabem no nicho da pessoa, com onde pesquisar, nota por critério, 1 linha por produto e fonte de cada dado, sem inventar vendas, preço ou comissão.
- Config ganhou `ferramentas_de_ranking`.

## 2026.12.14.2
- Novo nome: **Provador Viral** (`provador-viral`).
- Consistência total da modelo: rosto, maquiagem, unhas, cabelo, corpo, celular na mão, cenário e luz iguais em todo vídeo.
- Dois modos de entrega: pronto (vídeo final) ou prompt (prompt da imagem e do vídeo).
- Seis formatos que vendem: selfie no espelho com flash, provador de corpo inteiro (POV), troca de cor, giro mostrando as costas, detalhe na mão e sem rosto. Prompts de vídeo por formato e trava do produto.
- Pacote de conversão em 3 partes: 3 frases na tela com gatilhos, texto do link até 20 caracteres sem o nome da roupa, título com SEO e exatamente 5 hashtags.
- Nova seção de políticas do TikTok Shop e recriação de vídeo que viralizou (estrutura, nunca o conteúdo).
- Vídeo de 8 a 10 segundos, mostrando comprimento e cor real; vitrine organizada em playlists por categoria.

## 2026.12.14.1
- Primeira versão aberta para várias pessoas: tudo que é de uma conta (modelo, @, foto de referência, live, limites, metas) foi para o `config.md`.
- Método de edição da foto de referência, fidelidade à variação do anúncio, peça sem logo, AIDA em 8 segundos, pacote de venda, regras de texto, escolha de produto, cadência e conferência dupla como regras gerais.
- Novos: modelos de prompt, exemplo de pacote, lista de conferência, guia de produtos e `ferramentas/limpa_video.py`.
- Rótulo de conteúdo de IA ao postar quando a modelo é avatar com aparência real.
