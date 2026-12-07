"""Configurações compartilhadas do Space Invaders."""

import pygame

from pathlib import Path

# Diretórios do projeto. Os caminhos não dependem da pasta em que o jogo é iniciado.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
SOUNDS_DIR = ASSETS_DIR / "sounds"
FONTS_DIR = ASSETS_DIR / "fonts"

# Compatibilidade simples para os módulos que montam caminhos de recursos.
DIRECTORY = str(PROJECT_ROOT)
FONT = str(FONTS_DIR / "oxanium-semibold.ttf")

# Dimensões da janela.
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Paleta clássica do jogo e cores da interface.
WHITE = (245, 246, 255)
RED = (255, 74, 112)
BLACK = (5, 7, 24)
GREEN = (68, 232, 255)
GOLD = (255, 100, 220)
SPRINGREEN = (80, 239, 255)
TEAL = (0, 190, 180)

# Áudio (SM-14)
_sounds = []
_muted = False


def load_sound(path):
    """
    Carrega um efeito ou música e o registra, para que o estado de som
    (ligado ou desligado) valha para todos os sons do jogo, inclusive os
    criados depois, como a música da tela final.
    """
    sound = pygame.mixer.Sound(path)
    sound.set_volume(0 if _muted else 1)
    _sounds.append(sound)
    return sound


def is_muted():
    """Indica se o som do jogo está desligado."""
    return _muted


def toggle_mute():
    """Liga ou desliga o som de todos os sons já carregados."""
    global _muted
    _muted = not _muted
    for sound in _sounds:
        sound.set_volume(0 if _muted else 1)
