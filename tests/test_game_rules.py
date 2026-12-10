import pygame

import src.game as game_module
from src.game import SpaceInvaders
from src.settings import SCREEN_HEIGHT, SCREEN_WIDTH
from src.sprites import Block, Bullet, Edge, Invader


class DummyShip(pygame.sprite.Sprite):
    def __init__(self, position=(100, 100)):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.rect = self.image.get_rect(topleft=position)
        self.lifes = 3
        self.die_calls = 0

    def die(self):
        self.die_calls += 1
        self.lifes -= 1


class DummySound:
    def __init__(self):
        self.play_calls = 0

    def play(self):
        self.play_calls += 1


def make_game():
    game = object.__new__(SpaceInvaders)
    game.score = 0
    game.highscore = 10_000
    game.new_highscore = False
    game.window = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    game.explosion_image = pygame.Surface((20, 20))
    game.explosion_sound = DummySound()
    game.ship_sprite = DummyShip()
    game.ship = pygame.sprite.GroupSingle(game.ship_sprite)
    game.ship_shot = pygame.sprite.Group()
    game.invader_shot = pygame.sprite.Group()
    game.invaders = pygame.sprite.Group()
    game.mystery = pygame.sprite.Group()
    game.blocks = pygame.sprite.Group()
    game.bottom_edge = pygame.sprite.GroupSingle(
        Edge(SCREEN_WIDTH, 5, 0, SCREEN_HEIGHT - 40)
    )
    return game


def test_build_blocks_creates_four_rows_and_ten_columns():
    game = object.__new__(SpaceInvaders)

    blocks = game.build_blocks(1)

    assert len(blocks) == 40
    assert sorted({block.rect.y for block in blocks}) == [400, 410, 420, 430]
    assert min(block.rect.x for block in blocks) == 345
    assert max(block.rect.x for block in blocks) == 435


def test_ship_bullet_hitting_invader_removes_both_and_scores(monkeypatch):
    game = make_game()
    invader = Invader(pygame.Surface((20, 20)), 100, 100)
    ship_bullet = Bullet((100, 100), direction=1)
    game.invaders.add(invader)
    game.ship_shot.add(ship_bullet)
    monkeypatch.setattr(game_module, "choice", lambda values: 25)

    game.check_collisions()

    assert not game.invaders
    assert not game.ship_shot
    assert game.score == 25
    assert game.explosion_sound.play_calls == 1


def test_invader_bullet_hitting_ship_reduces_life_and_removes_bullet():
    game = make_game()
    enemy_bullet = Bullet((100, 100), direction=-1)
    game.invader_shot.add(enemy_bullet)

    game.check_collisions()

    assert not game.invader_shot
    assert game.ship_sprite.die_calls == 1
    assert game.ship_sprite.lifes == 2


def test_bullets_hitting_blocks_are_removed_with_the_block():
    game = make_game()
    block = Block()
    block.rect.topleft = (100, 100)
    game.blocks.add(block)
    ship_bullet = Bullet((100, 100), direction=1)
    game.ship_shot.add(ship_bullet)

    game.check_collisions()

    assert not game.blocks
    assert not game.ship_shot


def test_down_invader_moves_all_invaders_and_increases_speed_for_small_wave():
    game = object.__new__(SpaceInvaders)
    first = Invader(pygame.Surface((20, 20)), 10, 60, speed=1)
    second = Invader(pygame.Surface((20, 20)), 40, 60, speed=1)
    game.invaders = pygame.sprite.Group(first, second)

    game.down_invader([first, second])

    assert first.rect.y == 80
    assert second.rect.y == 80
    assert first.speed == 1.5
    assert second.speed == 1.5
