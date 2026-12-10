import pygame

from src.settings import BLACK, SPRINGREEN
from src.sprites import Block, Bullet, Edge


def test_edge_has_expected_dimensions_and_position():
    edge = Edge(5, 600, 10, 20)

    assert edge.rect.size == (5, 600)
    assert edge.rect.topleft == (10, 20)
    assert edge.image.get_at((0, 0)) == (39, 65, 70, 255)


def test_block_uses_configured_size_and_color():
    block = Block(color=BLACK, size=12)

    assert block.size == 12
    assert block.rect.size == (12, 12)
    assert block.image.get_at((0, 0)) == (*BLACK, 255)


def test_bullet_moves_up_with_positive_direction():
    bullet = Bullet((100, 200), direction=1, speed=8)

    bullet.update()

    assert bullet.direction == 1
    assert bullet.speed == 8
    assert bullet.rect.y == 192
    assert bullet.image.get_at((0, 0)) == (*SPRINGREEN, 255)


def test_bullet_moves_down_with_negative_direction():
    bullet = Bullet((100, 200), direction=-1, speed=4)

    bullet.update()

    assert bullet.rect.y == 204


def test_bullet_is_removed_when_it_leaves_the_top_edge():
    bullets = pygame.sprite.Group()
    bullet = Bullet((100, -20), direction=1)
    bullets.add(bullet)

    bullet.update()

    assert bullet not in bullets
