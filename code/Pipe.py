import pygame
from code.Entity import Entity


class Pipe(Entity):

    def __init__(self, name, position):
        super().__init__(name, position)

        self.surf = pygame.transform.scale(self.surf, (55, 230))
        self.rect = self.surf.get_rect(topleft=position)

        self.counted = False

    def move(self):
        self.rect.x -= 4