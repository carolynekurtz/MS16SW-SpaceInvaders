# Checklist de verificação manual (SM-06)

Use este checklist antes de cada entrega e antes de criar uma versão (tag).
Execute o jogo a partir da pasta raiz do projeto: `python spaceinvaders.py`.

- **Data:**
- **Responsável:**
- **Commit / branch testado:**
- **Versão do Python e do Pygame:**

Marque cada item com `[x]` quando conferido. Se algum item falhar, descreva o problema na coluna de observações do final e não entregue a versão.

## 1. Recursos carregados

- [ ] O jogo abre sem erro de arquivo não encontrado (imagens, sons e fonte).
- [ ] O fundo estrelado aparece durante a partida.
- [ ] A nave, os invasores, a nave-mãe, as barreiras e o coração das vidas aparecem corretamente.
- [ ] A explosão aparece quando um invasor ou a nave é atingido.
- [ ] Os textos usam a fonte do jogo e estão legíveis.

## 2. Inicialização e tela inicial

- [ ] `python spaceinvaders.py` abre a janela de 800x600.
- [ ] A tela inicial mostra o título e os comandos `ENTER : START` e `ESC : OUT`.
- [ ] A música do menu toca em repetição.
- [ ] A nave-mãe se movimenta e rebate nas bordas da tela.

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
- [ ] Eliminar todos os invasores leva ao nível seguinte.

## 5. Game over e tela final

- [ ] Ao perder todas as vidas, aparece `GAME OVER`.
- [ ] A tela final mostra `FINAL SCORE` com a pontuação correta.
- [ ] É possível voltar à partida a partir da tela final (reinício).

## 6. Encerramento

- [ ] `ESC` fecha o jogo na tela inicial.
- [ ] `ESC` fecha o jogo durante a partida.
- [ ] O botão de fechar da janela encerra o jogo sem erros no terminal.

## 7. Funcionalidades novas (conferir quando forem integradas)

- [ ] Pausa: a tecla `P` e o ícone pausam e retomam o jogo; os invasores não "disparam em rajada" ao retomar (SM-13).
- [ ] Som: a tecla `M` e o ícone silenciam e reativam efeitos e música, inclusive nas telas inicial e final (SM-14).
- [ ] Instruções: a janela aparece só na primeira partida, fecha pelo botão e pelo atalho, e não reaparece após o game over (SM-15).
- [ ] Recorde: o `HI-SCORE` persiste entre execuções e o jogo funciona sem o arquivo `highscore.json` (SM-18).

## Observações

| Item | Problema encontrado | Situação |
|------|---------------------|----------|
|      |                     |          |
