# Modelos de prompt

Sempre em inglês. Nunca coloque proporção, formato ou resolução: a pessoa escolhe na ferramenta.
Troque o que está entre `[ ]` pelos dados da config e do anúncio. Nunca descreva logo ou marca.

## Prompt da imagem (editar a foto de referência)

Mande junto: a foto de referência da modelo e a foto da variação exata do anúncio.

```
Edit the first image (the reference photo of the woman). Keep EVERYTHING identical: same face, same body shape and proportions, same skin with real pores, same hair ([cabelo]), same jewelry ([acessorios]), same phone ([celular]) held in the same hand, same pose in front of the same mirror, same room ([cenario]). Change ONLY her outfit: she now wears [descrição da peça com as palavras do anúncio: tecido, cor, corte, detalhes], exactly as in the second image, plain fabric with no logo, no brand, no print that is not in the listing. Complete the look with [peça complementar neutra e discreta], fitted and elegant, so it does not look like a second product. Same makeup ([maquiagem]), same nail color. [enquadramento do formato: waist-up mirror selfie with a strong phone flash bursting white on the side of her face near the phone | full-body mirror selfie from head to feet, shoes visible, the phone in front of her face hiding part of it]. Warm, slightly dim yellowish bedroom light, soft shadows, natural home look, not a studio. Hands, fingers, rings and nails perfectly formed.
```

## Prompt do vídeo, formato 1: selfie no espelho com flash (animar a foto editada)

```
Animate this exact photo. Same woman, same body, same face, same outfit, same jewelry and hair from the first to the last frame, no changes. Real-time speed, no slow motion, no sound. 0 to 1.5 seconds: she is already showing the outfit in the mirror, the phone flash bursts strong and white over the side of her face near the phone. 1.5 to 4 seconds: two or three natural moves to show the fit, she turns slightly to the side and smooths the side of the [peça] with her free hand. 4 to 6.5 seconds: she shows how the [peça] [benefício: ex. shapes the waist / falls loose and light] on her body, confident small smile. 6.5 to 8 seconds: she lowers her free hand (the hand that is not holding the phone) to hip height and points her index finger down toward the bottom-left corner of the frame, the viewer's left as seen in the final video, arm relaxed and slightly away from her body, hand and finger fully visible inside the frame, holding the point still for the last second. She never points up, sideways, to the right of the frame, at the phone or at herself. Her hand never touches her belly. Hair moves slowly or stays still, never blurred. Phone stays in the same hand the whole time. Warm, slightly dim home bedroom light.
```

## Prompt do vídeo, formato 2: provador de corpo inteiro (POV)

```
Animate this exact photo. Same woman, same body, same face, same makeup, same outfit, same jewelry and hair from the first to the last frame, no changes. Real-time speed, no slow motion, no sound. Full-body mirror selfie from head to feet, the phone in front of her face the whole time. 0 to 1.5 seconds: she is already standing in front of the mirror showing the [peça] from head to feet. 1.5 to 4 seconds: she shifts her weight, turns a little to one side and then the other so the length and the fit of the [peça] are clear. 4 to 6.5 seconds: she smooths the side of the [peça] with her free hand and shows [detalhe: the slit / the waist / how the fabric falls]. 6.5 to 8 seconds: she lowers her free hand (the hand that is not holding the phone) to hip height and points her index finger down toward the bottom-left corner of the frame, the viewer's left as seen in the final video, arm relaxed and slightly away from her body, hand and finger fully visible inside the frame, holding the point still for the last second. She never points up, sideways, to the right of the frame, at the phone or at herself. The [peça] keeps exactly the same shape, color and fabric in every frame. Her hand never touches her belly. Hair moves slowly or stays still, never blurred. Phone stays in the same hand. [luz da referência].
```

## Prompt do vídeo, formato 3: troca de cor

Gere um vídeo curto (2 segundos) por cor, cada um a partir da foto editada com aquela cor, com o mesmo prompt e a mesma pose, e junte os cortes na edição. A pose, o enquadramento e o corpo não podem mudar entre os cortes.

```
Animate this exact photo for 2 seconds. Same woman, same body, same face, same pose, same framing, same mirror and room. Real-time speed, no sound. She holds the pose, shifts her hips slightly and lets the [peça] in [cor] fall naturally. Nothing else changes. [luz da referência].
```

## Prompt do vídeo, formato 4: giro mostrando as costas

```
Animate this exact photo. Same woman, same body, same face, same makeup, same outfit, same jewelry and hair from the first to the last frame. Real-time speed, no slow motion, no sound. 0 to 1.5 seconds: she faces the mirror showing the front of the [peça]. 1.5 to 4 seconds: she turns slowly until her back faces the mirror and looks over her shoulder at the reflection, showing [detalhe das costas: the open back / the lace-up / the back of the fit]. 4 to 6.5 seconds: she turns back to the front and smooths the side of the [peça]. 6.5 to 8 seconds: she lowers her free hand (the hand that is not holding the phone) to hip height and points her index finger down toward the bottom-left corner of the frame, the viewer's left as seen in the final video, arm relaxed and slightly away from her body, hand and finger fully visible inside the frame, holding the point still for the last second. She never points up, sideways, to the right of the frame, at the phone or at herself. The [peça] keeps exactly the same shape, color and fabric in every frame. Hair stays smooth, never blurred. Phone stays in the same hand. Warm light from the mirror and the room.
```

## Gesto do CTA (vale para todo prompt de vídeo)

O final de todo prompt de vídeo usa este trecho fixo (seção "Gesto do CTA" do SKILL.md):

```
6.5 to 8 seconds: she lowers her free hand (the hand that is not holding the phone) to hip height and points her index finger down toward the bottom-left corner of the frame, the viewer's left as seen in the final video, arm relaxed and slightly away from her body, hand and finger fully visible inside the frame, holding the point still for the last second. She never points up, sideways, to the right of the frame, at the phone or at herself.
```

Se a mão livre aparece do lado direito da tela, acrescente: "She brings her free hand low across the front of her thigh, without covering the [peça], to point at the bottom-left corner of the frame." Nunca escreva "her left hand" ou "to her left": no espelho isso inverte.

## Trava do produto (vale para todo prompt)

Todo prompt de vídeo repete, com as palavras do anúncio, a forma, a cor e o tecido da peça e diz que ela não muda em nenhum quadro. Se o gerador mudar a peça no meio, refaça com essa frase mais no começo do prompt.

## Bloco de naturalidade (vai no fim de todo prompt)

Cole no fim de todo prompt de imagem e de vídeo:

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

Corte primeiro os adjetivos de luz e de clima; do bloco de naturalidade, mantenha no mínimo "filmed on a real phone at home, natural skin texture with pores, real fabric creases, no beauty filter, no glow". Nunca corte: identidade fixa (rosto, maquiagem, cabelo, corpo), trava do produto, peça sem logo, celular na mesma mão, flash forte no formato 1, mão longe da barriga e o gesto do CTA inteiro (mão livre, para baixo, rumo ao canto de baixo à esquerda da tela, mão visível).
