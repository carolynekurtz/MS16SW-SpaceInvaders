"""Controle principal e regras do jogo Space Invaders."""

from random import choice, randint
import json
from pathlib import Path

import pygame

from .settings import (
    BLACK,
    DIRECTORY,
    FONT,
    GOLD,
    GREEN,
    RED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WHITE,
    TEAL,
    is_muted,
    load_sound,
    toggle_mute,
)
from .sprites import Block, Edge, Invader, Mystery, Ship


class SpaceInvaders():
    """
    Classe que comanda os principais comandos do jogo.
    """

    def __init__(self):
        """
        Permite criar uma instáncia do jogo.
        """
        # Definindo os caminhos dos arquivos necessários para o jogo
        self.ship_shot = pygame.sprite.GroupSingle()
        self.invader_shot = pygame.sprite.Group()

       # Para colocar em tela cheia, use o comando:
        #     pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        # Coloca uma legenda para a janela
        pygame.display.set_caption("Space Invaders")
        # Coloca um í­cone na janela
        logo = pygame.image.load(DIRECTORY + "/assets/images/invader0.png")
        pygame.display.set_icon(logo)
        self.score = 0
        self.highscore_file = Path(DIRECTORY) / "highscore.json"
        self.highscore = self.load_highscore()
        self.new_highscore = False

        self.level = 0
        self.speed = 0
         # Cria um objeto pygame.font.Font com a fonte do jogo e o tamanho desejado.
        # Se a fonte fosse None, seria usada a fonte padrão do sistema.
        self.score_font = self.create_font(15)
        self.explosion_sound = load_sound(
            DIRECTORY + "/assets/sounds/invaderkilled.wav")

        # Carregando imagens necessárias
        self.path_image_ship = DIRECTORY + "/assets/images/ship.png"
        background_image = pygame.image.load(
            DIRECTORY + "/assets/images/back.png")
        explosion_image = pygame.image.load(
            DIRECTORY + "/assets/images/explosion.png")
        lifes_image = pygame.image.load(DIRECTORY + "/assets/images/heart.png")

        self.ship = pygame.sprite.GroupSingle(
            Ship(self.path_image_ship, (SCREEN_WIDTH - 50) // 2,
                 (SCREEN_HEIGHT - 110)))
        self.ship_sprite = self.ship.sprites()[0]
        mystery_image = pygame.image.load(
            DIRECTORY + "/assets/images/boss3.png")
        self.mystery_image = pygame.transform.scale(mystery_image, [71, 39])
        self.mystery = pygame.sprite.GroupSingle(
            Mystery(self.mystery_image, self.random_position(), 15))
        self.background = pygame.transform.scale(
            background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.lifes_image = pygame.transform.scale(lifes_image, (25, 25))
        self.explosion_image = pygame.transform.scale(explosion_image, (
            (SCREEN_WIDTH // 20), (SCREEN_WIDTH // 20)))
        self.clock = pygame.time.Clock()
        # Pausa (SM-13)
        self.paused = False
        self.pause_start = 0
        self.pause_font = self.create_font(60)
        self.pause_icon = pygame.image.load(
            DIRECTORY + "/assets/images/pause.png")
        self.play_icon = pygame.image.load(
            DIRECTORY + "/assets/images/play.png")
        self.pause_button_rect = self.pause_icon.get_rect(
            topleft=(SCREEN_WIDTH - 200, SCREEN_HEIGHT - 34))
        # Som (SM-14)
        self.sound_on_icon = pygame.image.load(
            DIRECTORY + "/assets/images/sound_on.png")
        self.sound_off_icon = pygame.image.load(
            DIRECTORY + "/assets/images/sound_off.png")
        self.sound_button_rect = self.sound_on_icon.get_rect(
            topleft=(SCREEN_WIDTH - 240, SCREEN_HEIGHT - 34))
        self.invaders = pygame.sprite.OrderedUpdates()
        self.invaders_direction = 1
        self.increment_speed = False

        self.left_edge = pygame.sprite.GroupSingle(
            Edge(5, SCREEN_HEIGHT, 0, 0))
        self.right_edge = pygame.sprite.GroupSingle(
            Edge(5, SCREEN_HEIGHT, 795, 0))
        self.bottom_edge = pygame.sprite.GroupSingle(
            Edge(SCREEN_WIDTH, 5, 0, 560))
        self.groups = pygame.sprite.Group(self.ship_shot, self.invader_shot,
                                          self.invaders, self.mystery)

        # Janela de instruções (SM-15)
        self.instructions_shown = False

    def load_highscore(self):
        """
        Carrega o maior recorde salvo no arquivo JSON.
        Se o arquivo não existir ou estiver inválido, retorna zero.
        """
        try:
            with open(self.highscore_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            highscore = data.get("highscore", 0)

            if isinstance(highscore, int) and highscore >= 0:
                return highscore

            return 0

        except (FileNotFoundError, json.JSONDecodeError, OSError, AttributeError):
            return 0

    def save_highscore(self):
        """
        Salva o maior recorde no arquivo JSON.
        """
        try:
            with open(self.highscore_file, "w", encoding="utf-8") as file:
                json.dump({"highscore": self.highscore}, file, indent=4)

        except OSError:
            print("Não foi possível salvar o recorde.")

    def update_highscore(self):
        """
        Atualiza o recorde quando a pontuação atual é maior.
        """
        if self.score > self.highscore:
            self.highscore = self.score
            self.new_highscore = True
            self.save_highscore()

    def random_position(self):
        """
        Escolhe aleatoriamente uma posição inicial no eixo x
        para a nave-mãe.
        """
        return choice([-1700, -1900, -2200, -2500, -1500])

    def home_screen(self):
        """
        Exibe a tela inicial mantendo os comandos originais:
        ENTER/SPACE inicia o jogo e ESC fecha a aplicação.
        """
        menu = True
        music_menu = load_sound(DIRECTORY + "/assets/sounds/menu.wav")
        music_menu.play(-1)

        background = pygame.image.load(
            DIRECTORY + "/assets/images/menu_background.png"
        ).convert()
        background = pygame.transform.scale(
            background, (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        logo = pygame.image.load(
            DIRECTORY + "/assets/images/logo.png"
        ).convert_alpha()
        logo_rect = logo.get_rect(topleft=(44, 67))

        menu_font = self.create_font(18)
        subtitle_font = self.create_font(13)

        # Mantém a nave-mãe animada na tela inicial.
        mystery = pygame.image.load(
            DIRECTORY + "/assets/images/boss1.png"
        ).convert_alpha()
        mystery = pygame.transform.scale(mystery, (100, 56))
        rect_mystery = mystery.get_rect(center=(SCREEN_WIDTH // 2, 285))
        speed = [3, 2]

        start_rect = pygame.Rect(44, 391, 332, 55)
        exit_rect = pygame.Rect(44, 459, 332, 55)

        def draw_menu_button(rect, label, color):
            """Desenha um botão do menu com borda, cantos e rótulo."""
            primary = rect == start_rect
            pygame.draw.rect(self.window, color if primary else BLACK, rect)
            pygame.draw.rect(self.window, color, rect, 1)
            label_surface = menu_font.render(label, True, BLACK if primary else WHITE)
            self.window.blit(label_surface, label_surface.get_rect(
                midleft=(rect.left + 20, rect.centery)))
            x, y = rect.right - 24, rect.centery
            pygame.draw.lines(self.window, BLACK if primary else color, False,
                              [(x - 4, y - 5), (x + 1, y), (x - 4, y + 5)], 2)

        subtitle = subtitle_font.render(
            "DEFEND THE GALAXY", True, GREEN
        )
        subtitle_rect = subtitle.get_rect(bottomleft=(45, 44))

        highscore_menu = menu_font.render(
            "HI-SCORE: %d" % self.highscore, True, GOLD
        )
        highscore_menu_rect = highscore_menu.get_rect(
            midleft=(45, 359)
        )

        while menu:
            if (rect_mystery.left < 0 or
                    rect_mystery.right > SCREEN_WIDTH):
                speed[0] = -speed[0]
            if (rect_mystery.top < 230 or
                    rect_mystery.bottom > 335):
                speed[1] = -speed[1]

            rect_mystery.x += speed[0]
            rect_mystery.y += speed[1]

            for event in pygame.event.get():
                self.handle_sound_event(event)
                wants_to_quit = (
                    event.type == pygame.QUIT or
                    (event.type == pygame.KEYDOWN and
                     event.key == pygame.K_ESCAPE)
                )
                if wants_to_quit:
                    music_menu.stop()
                    return False

                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.start_game()
                        music_menu.stop()
                        return True

            self.window.blit(background, (0, 0))
            self.window.blit(logo, logo_rect)
            self.window.blit(mystery, rect_mystery)
            self.window.blit(subtitle, subtitle_rect)
            self.window.blit(highscore_menu, highscore_menu_rect)

            draw_menu_button(
                start_rect, "START    /    ENTER OR SPACE", GREEN
            )
            draw_menu_button(
                exit_rect, "EXIT    /    ESC", TEAL
            )
            self.draw_sound_button()
            self.clock.tick(60)
            pygame.display.update()

    def final_screen(self):
        """
        Cria a tela final do jogo.
        """
        music_menu = load_sound(DIRECTORY + "/assets/sounds/menu.wav")
        music_menu.play(-1)
        self.game_over_screen()

        self.font50 = self.create_font(50)
        self.font20 = self.create_font(20)

        text1 = self.font50.render("FINAL SCORE: %d" % self.score, True, GOLD)
        text_highscore = self.font20.render(
            "HI-SCORE: %d" % self.highscore, True, GOLD
        )
        text2 = self.font20.render("ENTER  /  TRY AGAIN", True, WHITE)
        text3 = self.font20.render("ESC  /  EXIT", True, WHITE)

        if self.new_highscore:
            text_new_record = self.font20.render(
                "NEW HIGH SCORE!", False, GREEN
            )

        screen_center_x = SCREEN_WIDTH // 2

        text1_rect = text1.get_rect(
            center=(screen_center_x, SCREEN_HEIGHT - 350)
        )
        text_highscore_rect = text_highscore.get_rect(
            center=(screen_center_x, SCREEN_HEIGHT - 280)
        )

        if self.new_highscore:
            text_new_record_rect = text_new_record.get_rect(
                center=(screen_center_x, SCREEN_HEIGHT - 220)
            )

        text2_rect = text2.get_rect(
            center=(screen_center_x, SCREEN_HEIGHT - 100)
        )
        text3_rect = text3.get_rect(
            center=(screen_center_x, SCREEN_HEIGHT - 65)
        )

        final_background = pygame.image.load(
            DIRECTORY + "/assets/images/menu_background.png").convert()
        panel = pygame.Rect(100, 108, 600, 448)
        pygame.draw.rect(final_background, BLACK, panel)
        pygame.draw.rect(final_background, TEAL, panel, 1)
        pygame.draw.line(final_background, GOLD, (136, 184), (664, 184))
        heading = self.font20.render("FLIGHT REPORT", True, GREEN)
        final_background.blit(heading, heading.get_rect(center=(400, 150)))
        self.window.blit(final_background, (0, 0))
        self.window.blit(text1, text1_rect)
        self.window.blit(text_highscore, text_highscore_rect)

        if self.new_highscore:
            self.window.blit(text_new_record, text_new_record_rect)

        self.window.blit(text2, text2_rect)
        self.window.blit(text3, text3_rect)
        self.draw_sound_button(final_background)
        pygame.display.update()

        while True:
            for event in pygame.event.get():
                if self.handle_sound_event(event):
                    self.draw_sound_button(final_background)
                    pygame.display.update()
                if event.type == pygame.QUIT:
                    music_menu.stop()
                    pygame.quit()
                    exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        music_menu.stop()
                        self.score = 0
                        self.new_highscore = False
                        self.level = 0
                        self.speed = 0
                        self.ship = pygame.sprite.GroupSingle(
                            Ship(self.path_image_ship, (SCREEN_WIDTH) // 2, (SCREEN_HEIGHT - 110)))
                        self.ship_sprite = self.ship.sprites()[0]
                        self.start_game()
                        return

                    if event.key == pygame.K_ESCAPE:
                        music_menu.stop()
                        pygame.quit()
                        exit()

    def show_message_screen(self, message, color, duration_ms, x_offset):
        """
        Exibe uma mensagem centralizada na tela por um tempo determinado.

        Refatoração aplicada: Extract Method. O laço de exibição era idéntico
        em level_screen e game_over_screen (mudavam só o texto, a cor, a
        duração e a posição) e foi extraí­do para este método. Qualquer
        ajuste nessas telas deve ser feito aqui, em um só lugar.

        Parâmetros:
            message: texto exibido.
            color: cor do texto.
            duration_ms: duração da tela, em milissegundos.
            x_offset: valor usado para centralizar o texto na horizontal.
        """
        font = self.create_font(64)
        text = font.render(message, True, color)
        card = pygame.Rect(120, 211, 560, 177)
        wave_cleared = message.startswith("LEVEL:") and self.level > 1
        caption = (self.create_font(18).render("FORMATION CLEARED", True, GREEN)
                   if wave_cleared else None)
        text_rect = text.get_rect(center=(card.centerx, card.centery + (14 if caption else 0)))
        start = pygame.time.get_ticks()

        while ((pygame.time.get_ticks() - start) < duration_ms):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

            self.window.blit(self.background, [0, 0])
            pygame.draw.rect(self.window, BLACK, card)
            pygame.draw.rect(self.window, TEAL, card, 1)
            pygame.draw.rect(self.window, color, (card.x, card.y, 90, 4))
            if caption:
                self.window.blit(caption, caption.get_rect(center=(card.centerx, card.top + 37)))
            self.window.blit(text, text_rect)
            pygame.display.update()

    def level_screen(self):
        """
        Cria a tela que indica o ní­vel que irá iniciar.
        Ela dura 1 segundo (1000 milisegundos).
        """
        self.level += 1
        if (self.level > 1 and self.level < 6):
            self.speed += 0.3
        elif (self.level == 1):
            self.speed += 1

        # self.time marca o iní­cio do ní­vel e Ãé usado em update_direction.
        self.time = pygame.time.get_ticks()
        self.show_message_screen('LEVEL: ' + str(self.level), GOLD, 1000, 450)

    def game_over_screen(self):
        """
        Cria a tela de game over.
        Ela dura 1.5 segundo (1500 milisegundos).
        """
        self.show_message_screen('GAME OVER', RED, 1500, 600)

    def start_game(self):
        """
        Limpa todas as variáveis para que se possa iniciar o jogo.
        """
        self.groups.add(self.ship)
        self.invaders_direction = 1
        self.blocks = pygame.sprite.Group(self.build_blocks(0),
                                          self.build_blocks(1),
                                          self.build_blocks(2))
        self.invaders.empty()
        self.mystery.empty()
        self.invader_shot.empty()
        self.ship_shot.empty()
        if not self.instructions_shown:
            self.instructions_screen()
        self.level_screen()
        self.create_invaders()
        self.ship_sprite.initial_position()
        self.update()

    def build_blocks(self, number):
        """
        Constrói cada bloco que fica entre os invasores e a nave.
        Cada bloco é constituí­do de diversos pequenos blocos, o que facilita
        analisar as colisões.

        number: é o número do bloco, isso ajuda a indicar a posição
                que ele serÃá construí­do.
        """
        aux = pygame.sprite.Group()
        for row in range(4):
            for column in range(10):
                blocker = Block(color=TEAL)
                blocker.rect.x = 45 + (300 * number) + (column * blocker.size)
                blocker.rect.y = 400 + (row * blocker.size)
                aux.add(blocker)
        return aux

    def create_invaders(self):
        """
        Cria os invasores e coloca todos em um grupo.
        """

        enemy_types = [
            pygame.image.load(
                DIRECTORY + ("/assets/images/invader%d.png" % (i % 2))
            )
            for i in range(1, 8)
        ]
        x = 25

        # Preenchendo os invasores pelas colunas.
        for j in range(7):
            y = 60
            for i in range(5):
                sprite = pygame.transform.scale(enemy_types[i],
                                                ((SCREEN_WIDTH // 20), (SCREEN_WIDTH // 20)))
                self.invaders.add(Invader(sprite, x, y, self.speed))
                y += 45
            x += 62

    def show_ship_lives(self):
        """
        Mostra na tela as vidas que a nave possui.
        """
        y = 10
        for i in range(self.ship_sprite.lifes):
            self.window.blit(self.lifes_image, (y, 570))
            y += 40

    def enemy_shot(self):
        """
        Escolhe aleatoriamente um invasor para que ele realize algum disparo.
        """
        enemy = [i for i in self.invaders]

        for i in range(2):
            invader = choice(enemy)
            self.invader_shot.add(invader.shoot())

    def update(self):
        """
        Realiza todas as atualizações necessárias para o jogo.
        """
        score = self.score_font.render("SCORE: %d" % self.score, True, WHITE)

        current_time = pygame.time.get_ticks()

        if (current_time % 2000.0 < 20):
            self.enemy_shot()

        if ((len(self.mystery) == 0)):
            self.mystery.add(Mystery(self.mystery_image,
                             self.random_position(), 15))

        self.window.blit(self.background, [0, 0])
        self.window.blit(score, score.get_rect(midright=(782, 581)))

        highscore = self.score_font.render(
            "HI-SCORE: %d" % self.highscore, True, GOLD)
        self.window.blit(highscore, highscore.get_rect(midleft=(153, 581)))

        self.groups.draw(self.window)
        self.blocks.draw(self.window)

        self.groups.update(self.invaders_direction)
        self.update_direction()
        self.check_collisions()
        self.show_ship_lives()
        self.draw_pause_button()
        self.draw_sound_button(self.background)

        self.groups = pygame.sprite.Group(self.ship, self.ship_shot, self.invader_shot, self.invaders,
                                          self.left_edge, self.bottom_edge, self.right_edge, self.mystery)
        self.clock.tick(60)
        pygame.display.update()

    def check_collisions(self):
        """
        Realiza todas as checagens de colisões do jogo e as suas
        consequências.
        """

        # Se ocorrer uma colisão entre os projéteis da nave e de algum invasor,
        # ambos morrem e a pontuação aumenta entre 5 e 20 pontos.
        if pygame.sprite.groupcollide(self.ship_shot, self.invader_shot, True, True):
            self.score += randint(5, 20)

        # Colisão entre as balas e a borda inferior, apenas os disparos são mortos.
        pygame.sprite.groupcollide(
            self.invader_shot, self.bottom_edge, True, False)
        # Colisão entre os disparos dos invasores e os blocos, ambos morrem.
        pygame.sprite.groupcollide(self.invader_shot, self.blocks, True, True)
        # Colisão entre o disparo da nave e os blocos, ambos morrem.
        pygame.sprite.groupcollide(self.ship_shot, self.blocks, True, True)
        # Colisão entre os blocos e os invasores, apenas os blocos morrem.
        pygame.sprite.groupcollide(self.blocks, self.invaders, True, False)

        # Colisão entre a nave e os invasores
        if pygame.sprite.groupcollide(self.ship, self.invaders, False, False):
            self.ship_sprite.die()

        # Colisão entre a nave-mãe e o tiro da nave. A pontuação será um valor entre 25 e 55.
        if pygame.sprite.groupcollide(self.mystery, self.ship_shot, True, True):
            self.score += choice([25, 35, 45, 55])
            self.explosion_sound.play()

        # Colisão entre os disparos da nave e os invasores: ambos morrem, aparece
        # a imagem de explosão, toca o som e a pontuação aumenta em 10, 15, 20,
        # 25, 30, 35 ou 40 pontos.
        for hit_invaders in pygame.sprite.groupcollide(self.ship_shot, self.invaders, True, True).values():
            for invader in hit_invaders:
                self.explosion_sound.play()
                self.window.blit(self.explosion_image,
                                 (invader.rect.x, invader.rect.y))
                self.score += choice([10, 15, 20, 25, 30, 35, 40])

        # Verifica a colisão dos disparos realizados pelos invasores e a nave. Apenas o tiro morre.
        if (pygame.sprite.groupcollide(self.ship, self.invader_shot, False, True)):
            self.explosion_sound.play()
            self.window.blit(self.explosion_image,
                             (self.ship_sprite.rect.x, self.ship_sprite.rect.y))
            self.ship_sprite.die()

        self.update_highscore()

    def update_direction(self):
        """
        Atualiza a direção dos invasores.
        Já que os invasores são colocados na tela coluna a coluna é possí­vel
        saber quem são os primeiros e os últimos que foram inseridos para poder
        controlar os limites da tela.
        """
        invaders_list = self.invaders.sprites()
        first = invaders_list[0]
        last = invaders_list[-1]

        # Refatoração aplicada: Replace Nested Conditional with Guard Clauses.
        # Cláusula de guarda: se nenhum invasor chegou á  borda, não há nada a fazer.
        if not ((last.rect.x > (SCREEN_WIDTH - last.rect.width - 10)) or (first.rect.x < 10)):
            return

        self.invaders_direction *= -1
        current_time = pygame.time.get_ticks()
        if (current_time - self.time > (8000 // self.speed)):
            self.down_invader(invaders_list)

    def down_invader(self, invaders_list):
        """
        Movimenta cada invasor pelo eixo y.
        """
        for enemy in invaders_list:
            if len(self.invaders) <= 8:
                enemy.up_speed()

            enemy.down_invader()

    def create_font(self, size):
        """
        Cria a fonte do jogo no tamanho informado.

        size: tamanho da fonte em pontos.
        Retorna um objeto pygame.font.Font.
        """
        
        return pygame.font.Font(FONT, size)

    def can_shoot(self, event):
        """
        Indica se a nave pode atirar: o jogador apertou uma tecla de disparo
        (seta para cima ou espaço) e não há outro tiro da nave na tela.

        Refatoração aplicada: Decompose Conditional. A condição que ficava
        em uma linha só dentro de main foi extraída para este método, para
        que a regra de disparo tenha um nome e um lugar próprio.
        """
        pressed_shoot_key = event.key == pygame.K_UP or event.key == pygame.K_SPACE
        return pressed_shoot_key and not self.ship_shot

    def fire_ship_shot(self):
        """
        Cria o disparo da nave e o adiciona ao grupo de tiros.
        """
        self.ship_shot.add(self.ship_sprite.shoot())

    def toggle_pause(self):
        """
        Pausa ou retoma o jogo. Ao pausar, guarda o instante da pausa e
        exibe o aviso PAUSED. Ao retomar, soma o tempo parado a self.time,
        para que o controle de descida dos invasores (update_direction)
        não conte o tempo em que o jogo ficou parado.
        """
        if self.paused:
            self.time += pygame.time.get_ticks() - self.pause_start
            self.paused = False
        else:
            self.pause_start = pygame.time.get_ticks()
            self.paused = True
            self.show_paused_message()
        self.draw_pause_button()
        pygame.display.update()

    def show_paused_message(self):
        """
        Desenha o aviso PAUSED no centro da tela, sobre a última imagem do jogo.
        """
        card = pygame.Rect(193, 228, 414, 144)
        pygame.draw.rect(self.window, BLACK, card)
        pygame.draw.rect(self.window, TEAL, card, 1)
        pygame.draw.rect(self.window, GREEN, (card.x, card.y, 64, 4))
        text = self.pause_font.render("PAUSED", True, GOLD)
        text_rect = text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.window.blit(text, text_rect)

    def draw_pause_button(self):
        """
        Desenha o í­cone de pausa (ou de continuar, se o jogo está pausado).
        Antes, restaura o fundo na área do í­cone para não sobrepor o desenho anterior.
        """
        self.window.blit(self.background, self.pause_button_rect,
                         self.pause_button_rect)
        icon = self.play_icon if self.paused else self.pause_icon
        self.window.blit(icon, self.pause_button_rect)

    def handle_sound_event(self, event):
        """ 
        Alterna o som quando o jogador aperta M ou clica no ícone de som.
        Retorna True se o estado do som mudou.
        """
        pressed_key = event.type == pygame.KEYDOWN and event.key == pygame.K_m
        clicked_icon = (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
                        and self.sound_button_rect.collidepoint(event.pos))
        if pressed_key or clicked_icon:
            toggle_mute()
            return True
        return False

    def draw_sound_button(self, background=None):
        """
        Desenha o ícone de som ligado ou desligado.

        background: se for uma superfície, restaura o fundo da área do ícone;
        se for uma cor, preenche a área com ela; se for None, não limpa nada
        (para telas que redesenham tudo a cada quadro).
        """
        if isinstance(background, pygame.Surface):
            self.window.blit(background, self.sound_button_rect,
                             self.sound_button_rect)
        elif background is not None:
            pygame.draw.rect(self.window, background, self.sound_button_rect)
        icon = self.sound_off_icon if is_muted() else self.sound_on_icon
        self.window.blit(icon, self.sound_button_rect)

    def instructions_screen(self):
        """
        Exibe a janela de instruçõees com as teclas do jogo.
        Aparece só na primeira partida e fecha ao clicar no botão CLOSE
        ou ao apertar ENTER. O jogo não começaa enquanto ela está aberta.
        """
        title_font = self.create_font(50)
        text_font = self.create_font(20)
        lines = ["ARROWS : MOVE", "SPACE OR UP : SHOOT",
                 "P : PAUSE", "M : SOUND", "ESC : QUIT"]

        panel = pygame.Rect(0, 0, 560, 440)
        panel.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        button = pygame.Rect(0, 0, 240, 50)
        button.center = (SCREEN_WIDTH // 2, panel.bottom - 50)

        title = title_font.render("HOW TO PLAY", True, GOLD)
        button_text = text_font.render("CLOSE  /  ENTER", True, WHITE)

        opened = True
        while opened:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    opened = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if button.collidepoint(event.pos):
                        opened = False

            self.window.blit(self.background, [0, 0])
            pygame.draw.rect(self.window, BLACK, panel)
            pygame.draw.rect(self.window, TEAL, panel, 1)
            pygame.draw.rect(self.window, GOLD, (panel.x, panel.y, 84, 4))
            self.window.blit(title, title.get_rect(
                center=(SCREEN_WIDTH // 2, panel.top + 55)))

            y = panel.top + 130
            for line in lines:
                text = text_font.render(line, True, WHITE)
                self.window.blit(text, text.get_rect(
                    center=(SCREEN_WIDTH // 2, y)))
                y += 45

            pygame.draw.rect(self.window, TEAL, button)
            self.window.blit(
                button_text, button_text.get_rect(center=button.center))
            self.clock.tick(60)
            pygame.display.update()

        self.instructions_shown = True

    def main(self):
        """
        Método principal do jogo.
        """

        # Variável necessária para que o loop onde o jogo ocorre dure o tempo necessário.
        run = True
        menu = True

        while menu:
            command = self.home_screen()

            if not command:
                menu = False
                pygame.quit()
                exit()

            while run:
                if self.ship_sprite.lifes <= 0:
                    self.final_screen()
                    self.score = 0
                elif len(self.invaders) == 0:
                    self.start_game()
                else:
                    for event in pygame.event.get():
                        # Verificando se o usuário clicou na opção de fechar a janela.
                        if event.type == pygame.QUIT:
                            run, menu = False, False
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_ESCAPE:
                                run, menu = False, False
                            if event.key == pygame.K_p:
                                self.toggle_pause()
                            if self.can_shoot(event) and not self.paused:
                                self.fire_ship_shot()
                        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                            if self.pause_button_rect.collidepoint(event.pos):
                                self.toggle_pause()
                        if self.handle_sound_event(event):
                            self.draw_sound_button(self.background)
                            pygame.display.update()

                    if self.paused:
                        self.clock.tick(60)
                    else:
                        self.update()
