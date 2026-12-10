# Manutenção do Space Invaders

Esta seção apresenta as solicitações de mudança implementadas no projeto Space Invaders ao longo do trabalho de manutenção. A tabela descreve o que mudou no jogo, no código e na documentação, identifica o integrante responsável por cada solicitação e reúne links para consultar os resultados.

## Solicitações de manutenção

| SM | Responsável | Entrega e evidência | Estimativa revisada | Esforço real |
| --- | --- | --- | ---: | ---: |
| SM-01 | Samuel Martins | Padronizou os sprites e o fundo pela paleta do logotipo. O redesign posterior atualizou essa paleta e redesenhou os recursos. [Versão inicial da manutenção](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/fec91a3) | 5 h | 6 h |
| SM-02 | Samuel Martins | Reuniu imagens, sons e fontes em subpastas de `assets/` e atualizou os caminhos de carregamento. [Recursos](../assets/) | 2 h | 2 h |
| SM-03 | Samuel Martins | Documentou instalação, execução, controles e solução de problemas. O README atual também traz a demonstração do jogo. [README](../README.md) | 3 h | 2 h |
| SM-04 | Carolyne Kurtz | Corrigiu a codificação de textos e padronizou indentação e espaçamento com autopep8. [PR #11](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/11) | 3 h | 2 h |
| SM-05 | Carolyne Kurtz | Completou docstrings e comentários técnicos de classes e métodos, incluindo os parâmetros de projéteis. [Commit](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/f3662de) | 2 h | 2 h |
| SM-06 | Carolyne Kurtz | Ampliou o `.gitignore`, criou o checklist manual e registrou a execução de 07/12. [Modelo](../CHECKLIST.md) · [Registro preenchido](checklists/2026-12-07.md) | 1 h | 2 h |
| SM-07 | Vitoria Seibt | Padronizou os quatro arquivos de áudio usados no menu, no disparo e nas duas explosões. [Alterações nos WAV](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/55ac795) | 4 h | 7 h |
| SM-08 | Vitoria Seibt | Adotou Oxanium Semibold para os textos das telas e incluiu a licença da fonte. [Fontes e licença](../assets/fonts/) | 4 h | 3 h |
| SM-09 | Vitoria Seibt | O plano prevê LICENSE e CREDITS para o projeto e seus recursos. A licença da Oxanium está presente. Os dois documentos previstos não foram encontrados na versão demonstrada. | 4 h | 4 h |
| SM-10 | Leonardo Paniz | Guia de contribuição planejado. O arquivo CONTRIBUTING.md não foi encontrado na versão demonstrada. | 3 h | 2 h |
| SM-11 | Leonardo Paniz | Suíte versionada para Edge, Block e Bullet planejada. Não foi localizada na versão demonstrada. A regressão local do redesign está descrita na [revisão visual](revisao-visual.md). | 6 h | 7 h |
| SM-12 | Leonardo Paniz | CHANGELOG e metadados do site planejados. Na versão demonstrada, o [arquivo de configuração](../_config.yml) contém apenas o tema Cayman. Não foi localizado CHANGELOG.md. | 2 h | 2 h |
| SM-13 | Carolyne Kurtz | A tecla P e o ícone pausam e retomam a partida. O jogo desconta o tempo pausado ao calcular a descida dos invasores. [PR #3](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/3) | 5 h | 6 h |
| SM-14 | Carolyne Kurtz | A tecla M e o ícone alternam o áudio. A escolha também vale para sons carregados depois, como a música da tela final. [PR #10](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/10) | 4 h | 5 h |
| SM-15 | Carolyne Kurtz | A primeira partida exibe os comandos. Enter ou um clique em Close fecha o painel. [Tela de instruções](capturas/instrucoes.png) | 3 h | 3 h |
| SM-16 | Samuel Martins | Reorganizou o menu em torno do logotipo e da nave-mãe animada. Uma revisão posterior padronizou a cor das três barreiras. [PR #5](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/5) · [PR #7](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/7) | 4 h | 5 h |
| SM-17 | Samuel Martins | Separou configurações, sprites e controle do jogo em módulos, mantendo spaceinvaders.py como ponto de entrada. [Módulos](../src/) | 4 h | 6 h |
| SM-18 | Vitoria Seibt | Gravou o recorde em highscore.json e passou a exibi-lo no menu, na partida e no placar final. Nesta versão, o arquivo está versionado, embora o plano previsse ignorá-lo. [PR #9](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/9) | 6 h | 10 h |
| SM-19 | Leonardo Paniz | Integração contínua planejada para testes e estilo. A branch examinada não contém workflow em `.github/workflows/`. O GitHub retornou zero execuções de Actions e zero checks para o commit da PR examinado. | 4 h | 5 h |
| SM-20 | Leonardo Paniz | O histórico contém branches como `feature/sm-18`. Não foram encontrados templates de issue e PR nessa versão nem a tag remota v1.0.0 prevista no plano. | 3 h | 3 h |
| **Total** | **Equipe** | | **72 h** | **84 h** |

## Mudanças adicionais

Estas atividades ficaram fora das 20 solicitações da Entrega 5.

| Mudança | Responsável | Entrega e evidência | Estimativa | Esforço real |
| --- | --- | --- | ---: | ---: |
| Refatoração das transições e dos controles | Carolyne Kurtz | Extraiu o método comum às telas de transição, simplificou a saída do menu e a mudança de direção dos invasores e separou a condição de disparo da criação do tiro. [PR #1](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/1) · [PR #2](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/2) | 4 h | 5 h |
| Simplificação do código de jogo | Samuel Martins | Removeu um atributo de fonte sem uso, simplificou a construção de uma lista, deu nome a um cálculo de posição e eliminou uma variável temporária. [PR #8](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/8) | 3 h | 2 h |
| Refatoração de classes e métodos | Vitoria Seibt | Propôs quatro refatorações envolvendo constantes, extração de classe, transferência de método e eliminação de método intermediário. O commit `983c728` ficou fora da versão demonstrada. [PR #4](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/pull/4) | 4 h | 5 h |
| Redesign visual com tema de expedição orbital | Samuel Martins | Definiu a direção de arte, redesenhou os 14 PNGs e aplicou a nova identidade aos projéteis, barreiras, menu, placar e transições. A revisão incluiu testes locais dos controles e das colisões. [Direção de arte](direcao-de-arte.md) · [Revisão e capturas](revisao-visual.md) | 10 h | 12 h |
| Documentação da equipe e demonstração em GIF | Samuel Martins | Reuniu as solicitações e evidências de todos os integrantes, gravou o jogo em execução e atualizou o README para a apresentação. [Commit de documentação](https://github.com/carolynekurtz/MS16SW-SpaceInvaders/commit/4e8c0d5) | 3 h | 4 h |
| **Subtotal** | **Equipe** | **5 atividades adicionais** | **24 h** | **28 h** |

## Esforço por integrante

| Integrante | Plano · estimativa | Plano · real | Adicionais · estimativa | Adicionais · real | Estimativa total | Esforço total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Samuel Martins | 18 h | 21 h | 16 h | 18 h | 34 h | 39 h |
| Carolyne Kurtz | 18 h | 20 h | 4 h | 5 h | 22 h | 25 h |
| Vitoria Seibt | 18 h | 24 h | 4 h | 5 h | 22 h | 29 h |
| Leonardo Paniz | 18 h | 19 h | 0 h | 0 h | 18 h | 19 h |
| **Equipe** | **72 h** | **84 h** | **24 h** | **28 h** | **96 h** | **112 h** |
