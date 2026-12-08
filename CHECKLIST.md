# Checklist de verificação manual (SM-06)

Use este checklist antes de cada entrega e antes de criar uma versão (tag).
Execute o jogo a partir da pasta raiz do projeto: `python spaceinvaders.py`.

Este arquivo é o **modelo**: deixe-o em branco. Para registrar uma execução, copie-o para
`docs/checklists/AAAA-MM-DD.md` e preencha a cópia.

- **Data:**
- **Responsável:**
- **Commit / branch testado:**
- **Versão do Python e do Pygame:**

Marque cada item com `[x]` quando conferido. Se algum item falhar, descreva o problema na tabela de observações do final e não entregue a versão.

## 1. Recursos carregados

- [ ] O jogo abre sem erro de arquivo não encontrado (imagens, sons e fonte).
- [ ] O fundo estrelado aparece durante a partida.
- [ ] A nave, os invasores, a nave-mãe, as barreiras e o coração das vidas aparecem corretamente.
- [ ] A explosão aparece quando um invasor ou a nave é atingido.
- [ ] Os textos usam a fonte do jogo e estão legíveis.
- [ ] Os ícones de pausa e de som aparecem no canto inferior da partida.

## 2. Inicialização e tela inicial

- [ ] `python spaceinvaders.py` abre a janela de 800x600, sem mensagens de erro no terminal.
- [ ] A tela inicial mostra o logotipo, `DEFEND THE GALAXY`, o `HI-SCORE` e os botões `ENTER / SPACE START` e `ESC EXIT`.
- [ ] A música do menu toca em repetição.
- [ ] A nave-mãe se movimenta e rebate nas bordas da tela.
- [ ] O ícone de som aparece no canto inferior da tela inicial.

## 3. Controles

- [ ] `ENTER` e `Espaço` iniciam o jogo na tela inicial.
- [ ] Seta para a direita e seta para a esquerda movem a nave, sem sair da tela.
- [ ] `Espaço` e seta para cima disparam, com um tiro da nave por vez.
- [ ] Os sons de tiro e de explosão tocam nos momentos certos.

## 4. Partida

- [ ] A tela `LEVEL: 1` aparece por cerca de 1 segundo antes de começar.
- [ ] Os invasores se movem na horizontal e descem ao chegar na borda.
- [ ] Os invasores disparam de tempos em tempos.
- [ ] Acertar um invasor aumenta a pontuação e remove o invasor.
- [ ] Os tiros dos invasores danificam as barreiras e os tiros da nave também.
- [ ] Ser atingido reduz uma vida e a nave volta à posição inicial.
- [ ] A nave-mãe cruza a tela e acertá-la dá pontos.
- [ ] O placar mostra `SCORE` e `HI-SCORE`, e as vidas aparecem no canto inferior esquerdo.
- [ ] Eliminar todos os invasores leva ao nível seguinte.

## 5. Game over e tela final

- [ ] Ao perder todas as vidas, aparece `GAME OVER`.
- [ ] A tela final mostra `FINAL SCORE` com a pontuação correta e o `HI-SCORE`.
- [ ] Ao bater o recorde, aparece `NEW HIGH SCORE!`.
- [ ] `ENTER` reinicia a partida, com pontuação e vidas zeradas.

## 6. Encerramento

- [ ] `ESC` fecha o jogo na tela inicial.
- [ ] `ESC` fecha o jogo durante a partida e na tela final.
- [ ] O botão de fechar da janela encerra o jogo sem erros no terminal.

## 7. Funcionalidades adicionadas

- [ ] Instruções (SM-15): ao apertar `ENTER` na primeira partida, a janela `HOW TO PLAY` lista as teclas (setas, espaço ou seta para cima, `P`, `M` e `ESC`), fecha pelo botão `CLOSE` e por `ENTER`, e não reaparece após o game over nem nos níveis seguintes.
- [ ] Pausa (SM-13): `P` e o ícone pausam e retomam o jogo; aparece `PAUSED`; a tecla de disparo não atira pausado; os invasores não descem antes da hora ao retomar.
- [ ] Som (SM-14): `M` e o ícone silenciam e reativam efeitos e música na tela inicial, na partida (inclusive pausado) e na tela final; o ícone troca entre ligado e desligado; reiniciar mantém o estado escolhido.
- [ ] Recorde (SM-18): o `HI-SCORE` persiste entre execuções; sem o arquivo `highscore.json` o jogo abre com recorde zero; com o arquivo corrompido o jogo não trava.

## 8. Testes automatizados (quando estiverem integrados)

- [ ] `py -m pytest` passa sem falhas (SM-11).
- [ ] A verificação automática do GitHub Actions está verde (SM-19).

## Observações

| Item | Problema encontrado | Situação |
|------|---------------------|----------|
|      |                     |          |
