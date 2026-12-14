# Modelos de prompt

Sempre em inglês. Nunca coloque proporção, formato ou resolução: a pessoa escolhe na ferramenta.
Troque o que está entre `[ ]` pelos dados da config e do anúncio. Nunca invente logo ou marca. Logo ou estampa da própria peça só entra se está na foto do anúncio, e é copiado da foto, nunca descrito com texto.

## Formato do prompt: texto corrido, não JSON

Prompt em JSON (campos como "subject", "camera", "lighting") **não melhora** a fidelidade nem a consistência nestes geradores:
- O guia oficial do Nano Banana pede descrição narrativa em frases e, na edição, dizer o que muda e o que fica igual. Testes lado a lado em JSON e em texto deram imagens iguais, só com a variação normal do gerador.
- Veo/Flow, Kling e Grok entendem o JSON como texto comum: as chaves, aspas e chaves de bloco não têm sentido visual, só gastam caracteres. Nas ferramentas com limite de caracteres, isso tira espaço das travas que importam.
- O que trava o produto e a modelo são as fotos de referência, a edição em vez de geração e as frases de trava repetidas iguais.

Como usar a ideia de estrutura sem perder nada: antes de escrever, a skill preenche por dentro a ficha abaixo, campo por campo, e só então escreve o prompt em texto corrido, um bloco só, nesta ordem. Assim nenhum item fica de fora.

1. Imagens e papel de cada uma (1ª modelo, 2ª anúncio, depois ângulos)
2. O que muda (só a peça, com as palavras do anúncio) e a trava do produto e do cenário
3. Formato, enquadramento e ação por tempo (vídeo)
4. Luz da casa, de um lado
5. Gesto do CTA (vídeo)
6. Bloco de identidade, bloco de pele real, bloco de naturalidade

Se a pessoa pedir JSON mesmo assim, entregue em JSON com os mesmos campos e o mesmo texto, num bloco só, em inglês e sem proporção.

## Bloco de identidade (vai em todo prompt, sempre igual)

Nunca descreva o rosto com palavras: ele vem da foto. Esta frase de trava entra, palavra por palavra, no fim de todo prompt de imagem e de vídeo:

```
She is the same woman from the first image: identical face shape, eyes, eyebrows, nose, lips, moles and freckles, same hairline and hair part, same skin tone, same body shape and proportions. Do not beautify, slim, reshape or change her in any way.
```

Se mandar fotos de ângulo, acrescente:

```
The third and following images show the same woman from other angles; use them only to keep her face, hair and body exactly the same.
```

## Bloco de pele real (vai em todo prompt)

```
Real, unretouched skin: visible pores, fine vellus hair on the cheeks and jawline, slight natural redness and tone variation on the cheeks and nose, a light natural sheen on the forehead and nose, small natural asymmetry, the same moles and marks as in the reference. No beauty filter, no airbrushing, no smoothing, no makeup heavier than in the reference.
```

Palavras que alisam a pele e **nunca entram**: flawless, perfect skin, smooth skin, porcelain, glowing, beautiful, glamour, beauty shot, studio, 8k, ultra HD, masterpiece, hyperrealistic, cinematic, soft light, airbrushed.

Campo de prompt negativo (onde a ferramenta tiver):

```
airbrushed, plastic skin, waxy skin, smooth skin, beauty filter, CGI, doll-like, symmetrical face, different face, different woman
```

## Prompt da imagem (editar a foto de referência)

Mande nesta ordem: 1) a foto de referência da modelo, 2) a foto da variação exata do anúncio, 3) as fotos de ângulo da mesma modelo, se tiver. Junte no fim do prompt, no mesmo bloco de código da entrega, o bloco de identidade, o de pele real e o de naturalidade: a pessoa copia um bloco só.

```
Edit the first image (the reference photo of the woman). Only edit, do not create a new person. Keep EVERYTHING identical: same face, same body shape and proportions, same unretouched skin with visible pores, same hair ([cabelo]), same jewelry ([acessorios]), same phone ([celular]) held in the same hand, same pose in front of the same mirror, same room ([cenario]). Change ONLY her outfit: she now wears [descrição da peça com as palavras do anúncio: tecido, cor, corte, detalhes], exactly as in the second image, with no logo, brand or print that is not in the second image (any logo or print the piece has is copied exactly from the second image) and nothing added or removed. Complete the look with [peça complementar neutra e discreta], fitted and elegant, so it does not look like a second product. Same makeup ([maquiagem]), same nail color. [enquadramento do formato: waist-up mirror selfie with a strong phone flash bursting white on the side of her face near the phone | full-body mirror selfie from head to feet, shoes visible, the phone in front of her face hiding part of it]. Warm, slightly dim yellowish bedroom light from a lamp on one side, natural shadows that show the skin texture, natural home look, not a studio. Hands, fingers, rings and nails perfectly formed.
```

## Prompts de vídeo

Sempre a partir da foto editada e aprovada (imagem para vídeo). Junte no fim de cada prompt de vídeo, no mesmo bloco de código da entrega, o bloco de identidade, o de pele real e o de naturalidade.

## Prompt do vídeo, formato 1: selfie no espelho com flash (animar a foto editada)

```
Animate this exact photo. Same woman, same body, same face, same outfit, same jewelry and hair from the first to the last frame, no changes. Real-time speed, no slow motion, no sound. 0 to 1.5 seconds: she is already showing the outfit in the mirror, the phone flash bursts strong and white over the side of her face near the phone. 1.5 to 4 seconds: two or three natural moves to show the fit, she turns slightly to the side and smooths the side of the [peça] with her free hand. 4 to 6.5 seconds: she shows how the [peça] [benefício: ex. shapes the waist / falls loose and light] on her body, confident small smile. 6.5 to 8 seconds: she sweeps her free hand (the hand that is not holding the phone) down in one clear, smooth motion, from chest height down to below the hip, index finger leading toward the bottom-left corner of the frame, the viewer's left as seen in the final video, like inviting the viewer to tap the product card there; she can repeat the downward sweep once. Arm relaxed and slightly away from her body, hand and finger fully visible inside the frame the whole time. Never a frozen, static point; she never points up, sideways, to the right of the frame, at the phone or at herself. Her hand never touches her belly. Hair moves slowly or stays still, never blurred. Phone stays in the same hand the whole time. Warm, slightly dim home bedroom light.
```

## Prompt do vídeo, formato 2: provador de corpo inteiro (POV)

```
Animate this exact photo. Same woman, same body, same face, same makeup, same outfit, same jewelry and hair from the first to the last frame, no changes. Real-time speed, no slow motion, no sound. Full-body mirror selfie from head to feet, the phone in front of her face the whole time. 0 to 1.5 seconds: she is already standing in front of the mirror showing the [peça] from head to feet. 1.5 to 4 seconds: she shifts her weight, turns a little to one side and then the other so the length and the fit of the [peça] are clear. 4 to 6.5 seconds: she smooths the side of the [peça] with her free hand and shows [detalhe: the slit / the waist / how the fabric falls]. 6.5 to 8 seconds: she sweeps her free hand (the hand that is not holding the phone) down in one clear, smooth motion, from chest height down to below the hip, index finger leading toward the bottom-left corner of the frame, the viewer's left as seen in the final video, like inviting the viewer to tap the product card there; she can repeat the downward sweep once. Arm relaxed and slightly away from her body, hand and finger fully visible inside the frame the whole time. Never a frozen, static point; she never points up, sideways, to the right of the frame, at the phone or at herself. The [peça] keeps exactly the same shape, color and fabric in every frame. Her hand never touches her belly. Hair moves slowly or stays still, never blurred. Phone stays in the same hand. [luz da referência].
```

## Prompt do vídeo, formato 3: troca de cor

Gere um vídeo curto (2 segundos) por cor, cada um a partir da foto editada com aquela cor, com o mesmo prompt e a mesma pose, e junte os cortes na edição. A pose, o enquadramento e o corpo não podem mudar entre os cortes.

```
Animate this exact photo for 2 seconds. Same woman, same body, same face, same pose, same framing, same mirror and room. Real-time speed, no sound. She holds the pose, shifts her hips slightly and lets the [peça] in [cor] fall naturally. Nothing else changes. [luz da referência].
```

## Prompt do vídeo, formato 4: giro mostrando as costas

```
Animate this exact photo. Same woman, same body, same face, same makeup, same outfit, same jewelry and hair from the first to the last frame. Real-time speed, no slow motion, no sound. 0 to 1.5 seconds: she faces the mirror showing the front of the [peça]. 1.5 to 4 seconds: she turns slowly until her back faces the mirror and looks over her shoulder at the reflection, showing [detalhe das costas: the open back / the lace-up / the back of the fit]. 4 to 6.5 seconds: she turns back to the front and smooths the side of the [peça]. 6.5 to 8 seconds: she sweeps her free hand (the hand that is not holding the phone) down in one clear, smooth motion, from chest height down to below the hip, index finger leading toward the bottom-left corner of the frame, the viewer's left as seen in the final video, like inviting the viewer to tap the product card there; she can repeat the downward sweep once. Arm relaxed and slightly away from her body, hand and finger fully visible inside the frame the whole time. Never a frozen, static point; she never points up, sideways, to the right of the frame, at the phone or at herself. The [peça] keeps exactly the same shape, color and fabric in every frame. Hair stays smooth, never blurred. Phone stays in the same hand. Warm light from the mirror and the room.
```

## Gesto do CTA (vale para todo prompt de vídeo)

O final de todo prompt de vídeo usa este trecho fixo (seção "Gesto do CTA" do SKILL.md):

```
6.5 to 8 seconds: she sweeps her free hand (the hand that is not holding the phone) down in one clear, smooth motion, from chest height down to below the hip, index finger leading toward the bottom-left corner of the frame, the viewer's left as seen in the final video, like inviting the viewer to tap the product card there; she can repeat the downward sweep once. Arm relaxed and slightly away from her body, hand and finger fully visible inside the frame the whole time. Never a frozen, static point; she never points up, sideways, to the right of the frame, at the phone or at herself.
```

Se a mão livre aparece do lado direito da tela, acrescente: "Her downward sweep crosses low in front of her thigh, without covering the [peça], ending toward the bottom-left corner of the frame." Nunca escreva "her left hand" ou "to her left": no espelho isso inverte.

## Trava do produto e do cenário (vale para todo prompt)

Todo prompt de imagem e de vídeo repete, com as palavras do anúncio, a forma, a cor e o tecido da peça e diz que ela não muda. Entra no mesmo bloco, logo depois da descrição da peça:

```
The [peça] must match the second image exactly: same color and shade, same print, same fabric and thickness, same length, cut, neckline, straps, buttons, seams and details, same fit on the body. Do not add, remove or improve anything: no extra shine, lace, embroidery, belt, accessory, logo or color. If the [peça] has its own logo or print in the second image, copy it exactly from the second image, same size, position and colors, without changing or redrawing it; if the second image shows no logo, add none. Show only the colors and the number of pieces in the listing. The [peça] keeps exactly the same shape, color and fabric in every frame. The room stays exactly as in the first image, with no new objects.
```

Se o gerador mudar a peça no meio, refaça com esse trecho mais no começo do prompt.

## Bloco de naturalidade (vai no fim de todo prompt)

Entra no fim de todo prompt de imagem e de vídeo, no mesmo bloco:

```
Looks like it was filmed on a real phone at home, not a studio and not CGI. Natural skin texture with visible pores and small imperfections, no beauty filter, no glow, no plastic skin. Real fabric with natural creases and weight that moves with her body. Hands with five well-formed fingers in every frame. Natural blinking and small facial expressions. Loose strands of real hair. Slight phone camera grain, automatic focus and exposure, sharp background of the room, no artificial background blur. The mirror reflection matches her pose, the phone and the hand holding it. No on-screen text, no captions, no watermark, no distorted letters or logos.
```

Para vídeo, acrescente:

```
Human, slightly imperfect movement, never robotic, symmetrical or looping. Subtle handheld sway from the hand holding the phone. Real-time speed, no slow motion.
```

## Truques que evitam cara de IA e bloqueio

- Alguns geradores bloqueiam a palavra "identical". Se bloquear, troque por "consistent with the reference" ou "matching the reference".
- Peça de cor forte: acrescente "locked white balance, no color cast on her skin".
- Selfie: "subtle handheld sway consistent with a selfie grip". Nunca "static tripod" com o braço segurando o celular.
- Uma fonte de luz que faz sentido no cenário, dita onde fica ("warm lamp light from the left").
- 1 ou 2 objetos de casa no fundo, sem bagunça.
- Nunca pedir texto, legenda ou logo na geração: "no on-screen text, no captions, no watermark". O texto entra na edição ou no aplicativo.
- Gere uma vez e examine com a lista de conferência antes de gastar crédito refazendo.

## Quando o gerador tem limite de caracteres

Corte primeiro os adjetivos de luz e de clima; do bloco de identidade, mantenha no mínimo "same woman from the first image, identical face, same body, do not beautify or change her"; do bloco de pele, "real unretouched skin, visible pores, vellus hair, no beauty filter, no smoothing"; do bloco de naturalidade, mantenha no mínimo "filmed on a real phone at home, natural skin texture with pores, real fabric creases, no beauty filter, no glow". Nunca corte: identidade fixa (rosto, maquiagem, cabelo, corpo), trava do produto e do cenário (nada adicionado, tirado ou mudado na peça), celular na mesma mão, flash forte no formato 1, mão longe da barriga e o gesto do CTA inteiro (mão livre descendo em movimento até o canto de baixo à esquerda da tela, nunca parada, mão visível).
