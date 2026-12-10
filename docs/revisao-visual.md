# Revisão do redesign

A base é a master remota no commit 7b17443. A branch de trabalho é feature/redesign-visual-completo. A fonte presente no jogo, os áudios, o arquivo de recorde e o ponto de entrada continuam os mesmos.

## Arquivos para revisão

- Em assets/images foram redesenhados os 14 PNGs. back e menu_background são os cenários. ship, invader0, invader1, boss1 e boss3 compõem a frota. explosion e heart indicam impactos e vidas. pause, play, sound_on e sound_off compõem os controles. logo é a assinatura do menu. A janela usa o invasor quadrado como ícone.
- Em src/game.py mudaram a composição, os rótulos, a renderização do texto e os painéis de menu, instruções, HUD, pausa, transições e placar. A transição para o nível 2 em diante identifica a vitória sobre a formação anterior.
- Em src/sprites.py mudaram apenas as superfícies desenhadas de bordas, barreiras e projéteis. Em src/settings.py mudaram os valores das cores. Os sprites continuam usando os mesmos retângulos para se mover e colidir.
- O README aponta para a captura do menu atual. O GIF do menu anterior era usado apenas nessa referência.
- A direção artística está em direcao-de-arte.md. As sete imagens em capturas/ foram salvas diretamente da superfície do Pygame.

## Verificação executada

Windows, Python 3.12.14 e Pygame 2.6.1. O teste chamou a função principal do ponto de entrada, com os drivers virtuais de vídeo e áudio do SDL. Foram injetados eventos de teclado e mouse. Para atingir colisões e transições de forma determinística, o teste posicionou projéteis, reduziu a formação ao último invasor e ajustou as vidas antes da derrota. O recorde foi redirecionado para um arquivo temporário.

| Verificação | Resultado observado |
| --- | --- |
| Menu e instruções | Menu desenhado, M alternou o som, Espaço iniciou a partida e o clique fechou as instruções. |
| Primeira fase | 35 invasores, 120 células de barreira e três vidas na inicialização. |
| Movimento e tiros | Com estados de tecla simulados, a nave deslocou cinco pixels em cada direção. A tecla Espaço criou o tiro. O projétil subiu oito pixels em uma atualização e o invasor se deslocou na direção fornecida. |
| Colisões e placar | O tiro eliminou um invasor, aumentou a pontuação e gerou o arquivo de recorde. Um tiro inimigo destruiu uma célula. Outro acertou a nave e reduziu as vidas de três para duas. |
| Pausa e retomada | P ativou a pausa e o clique no botão retomou o jogo. |
| Vitória da rodada | A colisão com o último invasor acionou a abertura do nível 2. |
| Derrota e reinício | Com zero vidas, o jogo passou por GAME OVER e pelo placar final. Enter reiniciou com nível 1, três vidas e pontuação zero. Esc encerrou o laço da partida. |

As capturas foram inspecionadas em conjunto para conferir enquadramento, contraste e hierarquia. A validação foi automatizada. A saída sonora física e a resposta de dispositivos físicos não foram avaliadas.
