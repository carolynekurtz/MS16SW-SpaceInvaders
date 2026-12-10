# Manutenção do Space Invaders

A Entrega 5 distribuiu 20 solicitações entre quatro integrantes. A tabela compara o plano com a versão demonstrada na PR #13, no commit `0f42583`, sobre a `master` em `7b17443`. Cada nome indica o responsável definido no plano. Os links apontam para a implementação ou para o material que permite conferir o resultado.

**Esforço.** A estimativa revisada foi de 18 horas por integrante, 72 horas no total. A coluna “Real” deve receber as horas efetivamente trabalhadas, inclusive em itens ainda em andamento. O traço indica ausência de apontamento. Datas de commits e horas estimadas não medem o tempo trabalhado.

## Solicitações da Entrega 5

| SM | Responsável | Entrega e evidência | Estimativa revisada | Real |
| --- | --- | --- | ---: | ---: |
| SM-01 | Samuel Martins | Padronizou os sprites e o fundo pela paleta do logotipo. O redesign posterior atualizou essa paleta e redesenhou os recursos. [Versão inicial da manutenção](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/fec91a3) | 5 h | — |
| SM-02 | Samuel Martins | Reuniu imagens, sons e fontes em subpastas de `assets/` e atualizou os caminhos de carregamento. [Recursos](../assets/) | 2 h | — |
| SM-03 | Samuel Martins | Documentou instalação, execução, controles e solução de problemas. O README atual também traz a demonstração do jogo. [README](../README.md) | 3 h | — |
| SM-04 | Carolyne Kurtz | Corrigiu a codificação de textos e padronizou indentação e espaçamento com autopep8. [PR #11](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/11) | 3 h | — |
| SM-05 | Carolyne Kurtz | Completou docstrings e comentários técnicos de classes e métodos, incluindo os parâmetros de projéteis. [Commit](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/f3662de) | 2 h | — |
| SM-06 | Carolyne Kurtz | Ampliou o `.gitignore`, criou o checklist manual e registrou a execução de 07/12. [Modelo](../CHECKLIST.md) · [Registro preenchido](checklists/2026-12-07.md) | 1 h | — |
| SM-07 | Vitoria Seibt | Padronizou os quatro arquivos de áudio usados no menu, no disparo e nas duas explosões. [Alterações nos WAV](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/55ac795) | 4 h | — |
| SM-08 | Vitoria Seibt | Adotou Oxanium Semibold para os textos das telas e incluiu a licença da fonte. [Fontes e licença](../assets/fonts/) | 4 h | — |
| SM-09 | Vitoria Seibt | O plano prevê LICENSE e CREDITS para o projeto e seus recursos. A licença da Oxanium está presente. Os dois documentos previstos não foram encontrados na versão demonstrada. | 4 h | — |
| SM-10 | Leonardo Paniz | Guia de contribuição planejado. O arquivo CONTRIBUTING.md não foi encontrado na versão demonstrada. | 3 h | — |
| SM-11 | Leonardo Paniz | Suíte versionada para Edge, Block e Bullet planejada. Não foi localizada na versão demonstrada. A regressão local do redesign está descrita abaixo. | 6 h | — |
| SM-12 | Leonardo Paniz | CHANGELOG e metadados do site planejados. Na versão demonstrada, o [arquivo de configuração](../_config.yml) contém apenas o tema Cayman. Não foi localizado CHANGELOG.md. | 2 h | — |
| SM-13 | Carolyne Kurtz | A tecla P e o ícone pausam e retomam a partida. O jogo desconta o tempo pausado ao calcular a descida dos invasores. [PR #3](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/3) | 5 h | — |
| SM-14 | Carolyne Kurtz | A tecla M e o ícone alternam o áudio. A escolha também vale para sons carregados depois, como a música da tela final. [PR #10](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/10) | 4 h | — |
| SM-15 | Carolyne Kurtz | A primeira partida exibe os comandos. Enter ou um clique em Close fecha o painel. [Tela de instruções](capturas/instrucoes.png) | 3 h | — |
| SM-16 | Samuel Martins | Reorganizou o menu em torno do logotipo e da nave-mãe animada. Uma revisão posterior padronizou a cor das três barreiras. [PR #5](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/5) · [PR #7](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/7) | 4 h | — |
| SM-17 | Samuel Martins | Separou configurações, sprites e controle do jogo em módulos, mantendo spaceinvaders.py como ponto de entrada. [Módulos](../src/) | 4 h | — |
| SM-18 | Vitoria Seibt | Gravou o recorde em highscore.json e passou a exibi-lo no menu, na partida e no placar final. Nesta versão, o arquivo está versionado, embora o plano previsse ignorá-lo. [PR #9](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/9) | 6 h | — |
| SM-19 | Leonardo Paniz | Integração contínua planejada para testes e estilo. A branch examinada não contém workflow em `.github/workflows/`. O GitHub retornou zero execuções de Actions e zero checks para o commit da PR examinado. | 4 h | — |
| SM-20 | Leonardo Paniz | O histórico contém branches como `feature/sm-18`. Não foram encontrados templates de issue e PR nessa versão nem a tag remota v1.0.0 prevista no plano. | 3 h | — |
| **Total** | **Equipe** | **14 solicitações com implementação identificada e 6 sem entrega integral confirmada nesta versão.** | **72 h** | **—** |

## Outras mudanças registradas

- **Carolyne** extraiu o método comum das telas de transição, simplificou a condição de saída do menu, introduziu uma cláusula de guarda no movimento dos invasores e separou a decisão de atirar da criação do disparo. [PR #1](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/1) · [PR #2](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/2)
- **Samuel** removeu um atributo de fonte sem uso, substituiu um laço por uma compreensão de lista, nomeou um cálculo de posicionamento e eliminou uma variável temporária. [PR #8](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/8)
- **Vitoria** apresentou quatro refatorações para constantes, extração de classe, movimentação de método e eliminação de método intermediário. Na consulta de 10/12/2026, a PR estava aberta e o commit `983c728` estava fora da versão demonstrada. [PR #4](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/4)
- **Samuel** registrou o redesign orbital nos commits `32a6b60` e `0f42583`. A atualização abrange os 14 PNGs, projéteis, barreiras, interface e transições. [Direção de arte](direcao-de-arte.md) · [Revisão e capturas](revisao-visual.md)

## Conferência antes da demonstração

Em 10/12/2026, o jogo foi executado localmente com Python 3.12.14 e Pygame 2.6.1, usando vídeo e áudio virtuais. A comparação entre a master de referência e o redesign encontrou as mesmas posições e dimensões para a nave, os 35 invasores, as 120 células de barreira, as três bordas, os dois tipos de projétil e as áreas clicáveis de som e pausa. A nave-mãe manteve o mesmo tamanho de colisão. Sua posição inicial horizontal é sorteada pelo jogo.

O teste de partida confirmou movimento pelas setas, disparo, colisões com invasor, barreira e nave, pontuação, perda de vida, gravação de recorde, pausa pelo teclado, retomada por clique, avanço para o nível 2 e reinício após a derrota. As entradas foram simuladas, com posicionamento de projéteis para reproduzir os impactos. O GIF do README foi gravado em outra execução do jogo. [Demonstração](capturas/demonstracao.gif) · [Detalhes da regressão](revisao-visual.md)

## Apresentação em até 15 minutos

| Tempo | O que mostrar |
| --- | --- |
| 0–2 min | Abrir a [demonstração histórica anterior às manutenções](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/blob/5f37dc663c07724ecbd9e587dbc14fbeb0716520/images/telainicial.gif) e identificar o ponto de partida. |
| 2–6 min | Demonstrar a versão nova. Iniciar uma partida, fechar as instruções, mover, atirar, pausar e alternar o som. Mostrar as barreiras e o recorde. |
| 6–11 min | Percorrer o quadro por integrante. Comparar as estimativas com os apontamentos reais disponíveis e indicar os itens que ainda dependem de evidência. |
| 11–15 min | Discutir dificuldades e lições com exemplos do projeto. A mudança dos caminhos em assets afetou várias telas. A comparação dos retângulos permitiu revisar os sprites sem perder a referência de colisão. A execução local e a aba Checks oferecem evidências distintas. |
