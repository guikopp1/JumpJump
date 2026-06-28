import pygame
from code.Entity import Entity


class Bird(Entity):

    GRAVITY = 0.4
    JUMP_FORCE = -8

    def __init__(self, position):
        super().__init__("bird", position)

        self.surf = pygame.transform.scale(self.surf, (32, 48))
        self.rect = self.surf.get_rect(topleft=position)

        self.velocity = 0
        self.y = float(position[1])

    def jump(self):
        self.velocity = self.JUMP_FORCE

    def move(self):
        self.velocity += self.GRAVITY
        self.y += self.velocity
        self.rect.y = int(self.y)