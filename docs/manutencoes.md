# Manutenção do Space Invaders

Esta seção apresenta as solicitações de mudança implementadas no projeto Space Invaders ao longo do trabalho de manutenção. A tabela descreve o que mudou no jogo, no código e na documentação, identifica o integrante responsável por cada solicitação e reúne links para consultar os resultados.

## Implementações realizadas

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

