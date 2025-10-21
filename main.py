import pygame

# Initialize Pygame
pygame.init()

# Create a screen
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Add Sprites and Elements Separately")

# --- SPRITE SETUP ---
class Player(pygame.sprite.Sprite):
    def __init__(self, color, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

# Create sprite objects
sprite1 = Player((255, 0, 0), 100, 100)
sprite2 = Player((0, 255, 0), 250, 150)

# Make a sprite group
all_sprites = pygame.sprite.Group(sprite1, sprite2)
