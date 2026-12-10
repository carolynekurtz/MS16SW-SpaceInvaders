# SPACE INVADERS 🛸

[![Language](https://img.shields.io/badge/python-3.12-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Modules](https://img.shields.io/badge/modules-pygame-green?style=flat-square&logo=appveyor)](https://www.pygame.org/docs/)

**ALIENS ESTÃO INVADINDO A TERRA!**

Calma, essa é apenas a temática que do jogo Space Invaders!  
Sendo originalmente lançado em 1978 pela [TAITO CORPORATION](https://www.taito.com/) e desenhado por Tomohiro Nishikado, e depois licenciado pela Midway. Este joguinho foi um dos primeiros cuja temática era de tiro e que possuia gráficos bidimensionais. _O sucesso se estende até os dias atuais!_

O objetivo do jogo é destruir os aliens com a sua nave e dessa forma impedir que a invasão se concretize. Porém, não se pode dormir na direção, já que a qualquer momento os aliens podem te atingir e conseguir o que tanto querem: conquistar a Terra 🌎!

![Demonstração do redesign orbital em execução, do menu à partida e à pausa](docs/capturas/demonstracao.gif)

## Manutenções da equipe

O [registro das 20 solicitações de manutenção](docs/manutencoes.md) apresenta as contribuições de cada integrante, compara as horas previstas na Entrega 5 com o esforço real de cada atividade e inclui as mudanças adicionais realizadas ao longo do projeto.

[Menu](docs/capturas/menu.png) · [Partida](docs/capturas/partida.png) · [Pausa](docs/capturas/pausa.png) · [Placar final](docs/capturas/placar-final.png)

## Tópicos

- [SPACE INVADERS 🛸](#space-invaders-%f0%9f%9b%b8)
  - [Tópicos](#topicos)
    - [Eventos Essenciais em um jogo](#eventos-essenciais-em-um-jogo)
    - [Pygame](#pygame)
    - [Instalando o Pygame](#instalando-o-pygame)
    - [Executando o jogo](#executando-o-jogo)
    - [Estrutura do projeto](#estrutura-do-projeto)
    - [Detalhes da Construção do Jogo](#detalhes-da-construcao-do-jogo)
    - [Comandos](#comandos)
    - [Solução de problemas](#solução-de-problemas)
    - [Links Úteis](#links-uteis)
    - [Resposáveis pela manutenção](#responsaveis-pela-manutenção)
    - [Autores](#autores)

### Eventos Essenciais em um jogo

Para se construir um jogo é necessário ter conhecimento de quais eventos são importantes para o mesmo. Portanto, abaixo temos uma tabela com alguns desses eventos:

|            Eventos               |                                  Explicação                                          |
|:--------------------------------:|:------------------------------------------------------------------------------------:|
|               Surface            |              são as superfícies em _2D_ ou _3D_ onde se desenha o jogo.|
|               Display            | são os eventos que manipulam a tela, abrindo a possibilidade de atualizar ou configurar a tela, entre outras possibilidades.|
|               draw               |                 são os desenhos na superfície.  |
|               image              |        são as imagens. Este é o que possibilita a leitura ou gravação de imagem(ns). |
|               event              |                    são os eventos do jogo. |
|               font               |                 utilizado para trabalhar com fontes. |
|               transform          | permite rotacionar, espelhar, modificar ou cortar as imagens do jogo. |
|               mixer              |       facilita o trabalho com os sons no jogo.               |
|               Clock              |       trabalha com o tempo dos quadros do jogo.              |
|               sprite             |é uma imagem que faz parte do jogo, isto é, são os componentes que aparecem no jogo. Podendo se dividir em Sprite e Group (a classe Group serve para agrupar várias sprites).|

### Pygame

PyGame é um módulo<sup>[1](#footnote-1)</sup> usado na programação de jogos 2D, escrito utilizando C e Python. Ele pode ser executado em todas as principais plataformas e fornece ferramentas simples para gerenciar ambientes gráficos complexos, com movimentos e sons.  
Alguns módulos presentes em pygame são:  


|            Módulo                |               Funcionalidade                                    |
|:--------------------------------:|:---------------------------------------------------------------:|
|               cursors            |            carrega imagens de cursores, como mouse.              |
|               display            |             controla a exibição da janela ou tela.              |
|                draw              |           desenha formas simples sobre uma Surface.             |
|                event             |              controla eventos e fila de eventos.                |
|                font              |                    cria e renderiza fontes.                     |
|                image             |                    salva e carrega imagens.                     |
|              joystick            |             controla dispositivos joystick.                     |
|                 key              |                       controla o teclado.                       |
|                locals            |                contém constantes de Pygame.                     |
|                mixer             |                     carrega e executa sons.                     |
|                mouse             |                       controla o mouse.                         |
|               movie              |                executa filmes no formato mpeg.                  |
|                time              |                     controla a temporização.                    |
|             transform            |    permite redimensionar e mudar a orientação de imagens.       |
|               cdrom              |    gerencia o dispositivo de CD-ROM e a execução do áudio.      |
|              sndarray            |                    manipula sons com NumPy.                     |
|             surfarray            |                   manipula imagens com NumPy.                   |


FONTE: [LINK](http://www.labtime.ufg.br/cgames/pdf/CProgPy_Pygame.pdf)

### Instalando o Pygame

Para executar o jogo, é necessário ter o Python instalado.

Recomenda-se utilizar o Python 3.12. A versão utilizada no desenvolvimento e nos testes deste projeto foi o Python 3.12.10.

Para verificar se o Python está instalado, execute no terminal:

```bash
py -3.12 --version
```
Caso o Python não esteja instalado, ele pode ser obtido através do site oficial:

https://www.python.org/downloads/

Após instalar o Python, instale o Pygame utilizando o comando:

```bash
py -3.12 -m pip install pygame
```

Para verificar se o Pygame foi instalado corretamente:

```bash
py -3.12 -m pygame --version
```

A versão utilizada nos testes deste projeto foi o Pygame 2.6.1.

### Executando o jogo

Para obter o projeto, clone o repositório utilizando o comando:

```bash
git clone https://github.com/carolynekurtz/MS16SW-SpaceInvaders.git
```

Em seguida, entre na pasta do projeto:

```bash
cd MS16SW-SpaceInvaders
```

Com o Python e o Pygame instalados, execute o jogo com:

```bash
py -3.12 spaceinvaders.py
```

Após a execução do comando, a janela do jogo deverá ser aberta.

### Estrutura do projeto

O projeto está organizado em módulos para separar as configurações, os elementos visuais e o controle do jogo. Os recursos gráficos, sonoros e a fonte ficam na pasta `assets`.

```text
MS16SW-SpaceInvaders/
├── assets/
│   ├── fonts/
│   ├── images/
│   └── sounds/
├── src/
│   ├── __init__.py
│   ├── settings.py
│   ├── sprites.py
│   └── game.py
├── spaceinvaders.py
└── README.md
```

- `src/settings.py`: reúne dimensões da janela, cores e caminhos dos recursos.
- `src/sprites.py`: contém as classes dos elementos do jogo, como nave, invasores, projéteis e barreiras.
- `src/game.py`: contém a classe principal `SpaceInvaders` e o fluxo do jogo.
- `spaceinvaders.py`: inicializa o Pygame e executa o jogo.
- `assets/images/`: contém as imagens usadas na interface e durante as partidas.
- `assets/sounds/`: contém os efeitos sonoros e a música.
- `assets/fonts/`: contém a fonte pixelada usada nas telas do jogo.

Os caminhos dos recursos são resolvidos a partir da localização do projeto, portanto o jogo pode ser iniciado de outra pasta sem perder acesso às imagens, aos sons ou à fonte.

### Detalhes da Construção do Jogo

Para a construção deste projeto foi necessário criar diversas classes com o objetivo de facilitar o tratamento de colisões, representação de entidades importantes para a jogabilidade, entre outros motivos. Algumas das classes criadas foram:

<table style="text-align:center">
  <tr>
    <td>Edge</td>
    <td>Estrutura criada para facilitar a análise de colisões com as bordas.</td>
  </tr>
  <tr>
    <td>Block</td>
    <td>Responsável por criar barreiras que protegem a nave.</td>
  </tr>
  <tr>
    <td>Ship</td>
    <td>Classe que representa a nave do jogador.</td>
  </tr>
  <tr>
    <td>Invader</td>
    <td>Classe que representa os invasores.</td>
  </tr>
  <tr>
    <td>Mystery</td>
    <td>É a representação da nave Mystery presente no jogo tradicional.</td>
  </tr>
  <tr>
    <td>Bullet</td>
    <td>Classe que representa as balas de todos os objetos que realizam disparos.</td>
  </tr>
  <tr>
    <td>SpaceInvaders</td>
    <td>Classe principal responsável por toda a lógica do jogo.</td>
  </tr>
</table>

### Comandos

Para realizar comandos no jogo, é necessário apenas o uso do teclado. A listagem está abaixo:

<table style="text-align:center">
  <tr>
    <td>Iniciar o jogo</td>
    <td><code>ENTER</code> ou <code>SPACE</code></td>
  </tr>
  <tr>
    <td>Movimentar a nave</td>
    <td>Setas direcionais (<code>←</code> ou <code>→</code>)</td>
  </tr>
  <tr>
    <td>Realizar disparo</td>
    <td>Seta direcional (<code>↑</code>) ou <code>SPACE</code></td>
  </tr>
  <tr>
    <td>Pausar ou retomar o jogo</td>
    <td><code>P</code> ou botão de pausa na tela</td>
  </tr>
  <tr>
    <td>Reiniciar o jogo (na tela de Game Over)</td>
    <td><code>ENTER</code></td>
  </tr>
  <tr>
    <td>Fechar ou encerrar o jogo</td>
    <td><code>ESC</code> ou clicar no botão de fechar da janela</td>
  </tr>
</table>

Na primeira partida, uma tela de instruções apresenta os principais comandos. Para fechá-la, pressione <code>ENTER</code> ou clique em <code>CLOSE</code>.

### Solução de problemas

**Pygame não encontrado**

Caso apareça uma mensagem informando que o módulo `pygame` não foi encontrado, instale o Pygame utilizando:

```bash
py -3.12 -m pip install pygame
```

Python não encontrado

Verifique se o Python 3.12 está instalado executando:

```
py -3.12 --version
```

Caso o comando não seja reconhecido, instale o Python através do site oficial:

https://www.python.org/downloads/

Erro ao carregar imagens, sons ou fontes

Verifique se a pasta assets está presente na raiz do projeto e se suas subpastas estão organizadas da seguinte maneira:

assets/
├── fonts/
├── images/
└── sounds/

Também verifique se os arquivos necessários estão presentes dentro de suas respectivas pastas.

### Links Úteis

* [Apresentação feita em sala de aula](https://bit.ly/2XuTkxo)
* [A documentação oficial do Pygame é muito fácil de ser utilizada!](https://www.pygame.org/docs/)
* [Esse material do curso realizado pela UFG!](http://www.labtime.ufg.br/cgames/pdf/CProgPy_Pygame.pdf)
* [Repositório do Pygame no Github](https://github.com/pygame/pygame)
* [Material: Programação em Python e Introdução ao Pygame](http://www.dainf.ct.utfpr.edu.br/petcoce/wp-content/uploads/2013/09/document.pdf)
* Dúvidas com Python Orientado à Objetos?
    * [Matéria da página Medium que pode ajudar](https://medium.com/@nicolasbontempo/programando-python-orientado-a-objetos-d0069b2f1eb5)
    * [Material da UNESP - Campus de Ilha Solteira](https://www.dcc.ufrj.br/~fabiom/mab225/pythonoo.pdf)
 * Qual cor usar? [Acesse aqui!](http://www.erikasarti.com/html/tabela-cores/)
  
  ### Responsáveis pela manutenção

As alterações e melhorias realizadas neste repositório foram desenvolvidas pelos integrantes do grupo como parte da atividade de manutenção de software.

Integrantes:

- Carolyne Kurtz
- Leonardo Paniz
- Samuel Vithor Oliveira Martins
- Vitoria Seibt

### Autores

Código desenvolvido para auxiliar aos alunos da disciplina de Laboratório de Programação I  
**Autores:**  
* [Higor Santos](https://github.com/HigorSnt)  
* [Mateus Alves](https://github.com/mateustranquilino)
  

<p align="center">
  <img src="http://alumni.computacao.ufcg.edu.br/static/logica/images/logo.png"/>  
</p>
  
  
1. <a name="footnote-1"></a> Módulos são arquivos que contêm definições e instruções de Python, ou seja, qualquer arquivo _.py_ é um módulo!


## License and Credits

The licensing status of this project and the attribution of third-party resources are documented in the following files:

- [LICENSE](LICENSE): licensing status and information about the original project.
- [CREDITS.md](CREDITS.md): original authorship, third-party resources, fonts and maintenance contributors.

Third-party resources retain their respective licenses and terms of use.

