"""Sprites e entidades visuais do Space Invaders."""

import pygame

from .settings import (
    DIRECTORY,
    RED,
    SCREEN_WIDTH,
    SPRINGREEN,
    WHITE,
    load_sound,
)


class Edge(pygame.sprite.Sprite):
    """
    Estrutura criada para facilitar a análise de colisões com as bordas.
    """

    def __init__(self, width, height, x, y):
        """
        Cria as bordas do jogo.

        width: largura da borda.
        height: altura da borda.
        x: posição no eixo x.
        y: posição no eixo y.
        """
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((width, height))
        self.image.fill((39, 65, 70))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


class Block(pygame.sprite.Sprite):
    """
    Responsável por criar barreiras que protegem a nave.
    """

    def __init__(self, color=WHITE, size=10):
        """
        Cria cada bloco com uma determinada cor e tamanho.

        color: cor que o bloco terá.
        size: tamanho de cada quadrado.
        """
        pygame.sprite.Sprite.__init__(self)
        self.color = color
        self.size = size
        self.image = pygame.Surface([self.size, self.size])
        self.image.fill(color)
        pygame.draw.line(self.image, (111, 176, 157), (1, 1), (size - 2, 1))
        pygame.draw.line(self.image, (27, 76, 80), (0, size - 1), (size - 1, size - 1))
        self.rect = self.image.get_rect()


class Ship(pygame.sprite.Sprite):
    """
    Classe que representa a nave do jogador.
    """

    def __init__(self, path, pos_x, pos_y, speed=5):
        """
        Cria uma nave.

        path: caminho onde está a imagem que representa a nave.
        pos_x: posição inicial da nave no eixo x.
        pos_y: posição inicial da nave no eixo y.
        speed: velocidade que a nave se deslocarÃ¡. Por padrão ela é 5px.
        """
        pygame.sprite.Sprite.__init__(self)
        self.__initial_position = (pos_x, pos_y)
        # Carregando a imagem da nave
        self.__image = pygame.image.load(path)
        self.image = pygame.transform.scale(self.__image, (60, 60))
        self.rect = self.image.get_rect()
        self.rect.x = pos_x
        self.rect.y = pos_y
        self.speed = speed
        # A nave inicia com 3 vidas
        self.lifes = 3
        # Sons que a nave possui quando atira ou quando são atingida
        self.__sound_shot = load_sound(DIRECTORY + "/assets/sounds/shoot.wav")
        self.__ship_explosion = load_sound(
            DIRECTORY + "/assets/sounds/shipexplosion.wav")

    def initial_position(self):
        """
        Define as posições iniciais da nave.
        """
        self.rect.x = self.__initial_position[0]
        self.rect.y = self.__initial_position[1]

    def die(self):
        """
        Assim que a nave é atingida esse método é chamado para realizar as devidas
        ações que são necessárias.
        As ações são: reproduzir o som de explosão definido na construção do objeto,
        retornar a nave á posição inicial e reduzir a sua quantidade de vidas.
        """
        self.__ship_explosion.play()
        self.initial_position()
        self.lifes -= 1

    def shoot(self):
        """
        Método que permite a nave atirar.
        Ao ser chamado é liberado o som de tiro e criado um projétil.
        """
        self.__sound_shot.play()
        bullet = Bullet(self.rect.midtop, 1)
        return bullet

    def update(self, *args):
        """
        Método que realiza a atualização da posição da nave á medida que o
        jogador a movimenta.
        """
        # Se estiver pressionando o botão da seta da direita
        if pygame.key.get_pressed()[pygame.K_RIGHT]:
            if self.rect.right < (SCREEN_WIDTH - self.speed):
                self.rect.x += self.speed
        # Se estiver pressionando o botã£o da seta da esquerda
        elif pygame.key.get_pressed()[pygame.K_LEFT]:
            if self.rect.left > self.speed:
                self.rect.x -= self.speed

    def __str__(self):
        """
        Representação textual do objeto, indicando a sua posição atual.
        """
        return "Ship in (%s, %s)" % (self.rect.x, self.rect.y)


class Invader(pygame.sprite.Sprite):
    """
    Classe que representa os invasores.
    """

    def __init__(self, sprite, pos_x, pos_y, speed=1):
        """
        Método responsável por criar cada invasor.

        sprite: imagem que representa cada invasor.
        pos_x: posição inicial do invasor no eixo x.
        pos_y: posição inicial do invasor no eixo y.
        speed: velocidade em que cada objeto se movimenta.
        """
        pygame.sprite.Sprite.__init__(self)
        self.image = sprite
        self.rect = sprite.get_rect()
        self.rect.x = pos_x
        self.rect.y = pos_y
        self.speed = speed

    def shoot(self):
        """
        Método que permite cada invasor disparar.
        """
        bullet = Bullet(self.rect.midtop, -1, speed=4, color=RED)
        return bullet

    def up_speed(self):
        """
        Aumenta a velocidade com que cada invasor se movimenta.
        """
        self.speed += 0.5

    def down_invader(self):
        """
        Método que movimenta os sprites ao longo do eixo y.
        """
        self.rect.y += 20

    def update(self, direction):
        """
        Método que movimentas os sprites ao longo do eixo x.
        """
        self.rect = self.rect.move(self.speed * direction, 0)

    def __str__(self):
        """
        Representação textual do objeto, indicando a sua posição atual.
        """
        return "Invader in (%s, %s)" % (self.rect.x, self.rect.y)


class Mystery(pygame.sprite.Sprite):
    """
    Classe que representa a Mystery do jogo tradicional.
    """

    def __init__(self, sprite, pos_x, pos_y, speed=2.7):
        """
        Método responsável por criar a nave-mãe.

        sprite: imagem que representa a nave.
        pos_x: posiçã£o inicial da nave no eixo x.
        pos_y: posição inicial da nave no eixo y.
        speed: velocidade em que a nave se movimenta.
        """
        pygame.sprite.Sprite.__init__(self)
        self.image = sprite
        self.rect = self.image.get_rect(topleft=(pos_x, pos_y))
        self.speed = speed

    def update(self, *args):
        """
        Move a nave-mãe para a direita a cada atualização. Quando passa de
        200 px além da largura da tela, o sprite é removido do grupo (kill).
        """

        if (self.rect.x >= (SCREEN_WIDTH + 200)):
            self.kill()
        else:
            self.rect = self.rect.move(self.speed, 0)


class Bullet(pygame.sprite.Sprite):
    """
    Classe que representa as balas de todos os objetos que realizam disparos.
    """

    def __init__(self, pos_xy, direction, color=SPRINGREEN, speed=8):
        """
        Constrói um objeto do tipo Bullet.

        pos_xy: ponto (x, y) do meio da borda superior do sprite que disparou.
        direction: 1 para disparos da nave (o projétil sobe) e -1 para
        disparos dos invasores (o projétil desce).
        speed: velocidade em pixels por atualização. Por padrão é 8 px.
        O valor guardado em self.speed é speed * direction.
        color: cor do projétil. Por padrão é ciano (SPRINGREEN).
        """
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((5, 10))
        self.image.fill(color)
        pygame.draw.rect(self.image, WHITE, (2, 1, 1, 8))
        self.rect = self.image.get_rect()
        self.rect.x = pos_xy[0]
        self.rect.y = pos_xy[1]
        self.direction = direction
        self.speed = speed * direction

    def update(self, *args):
        """
        Move o projétil na vertical, subtraindo self.speed de rect.y
        (direction 1 sobe, direction -1 desce). O sprite é removido (kill)
        quando sai pelo topo da tela. Os disparos dos invasores descem e são
        removidos na colisão com a borda inferior (check_collisions).
        """
        self.rect.y -= self.speed
        if self.rect.bottom <= 0:
            self.kill()
