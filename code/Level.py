import pygame
import random

from code.Const import WINDOW_HEIGHT
from code.Entity import Entity
from code.EntityFactory import EntityFactory


class Level:

    def __init__(self, window, name, game_mode):
        self.window = window
        self.name = name
        self.game_mode = game_mode

        self.entity_list: list[Entity] = []

        # Background
        self.entity_list.extend(EntityFactory.get_entity('1'))

        # Player
        self.player = EntityFactory.get_entity(
            'bird',
            (100, 150)
        )

        self.entity_list.append(self.player)

        # Controle dos canos
        self.pipe_timer = 0

        # Pontuação
        self.score = 0

        self.font = pygame.font.SysFont("Arial", 40)

    def run(self):

        clock = pygame.time.Clock()

        while True:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_SPACE:
                        self.player.jump()

            self.pipe_timer += 1

            if self.pipe_timer >= 100:

                abertura = random.randint(80, 180)

                pipe_top = EntityFactory.get_entity(
                    'pipe_top',
                    (580, abertura - 250)
                )

                pipe_bottom = EntityFactory.get_entity(
                    'pipe_bottom',
                    (580, abertura + 120)
                )

                self.entity_list.append(pipe_top)
                self.entity_list.append(pipe_bottom)

                self.pipe_timer = 0

            for ent in self.entity_list:
                ent.move()

            for ent in self.entity_list[:]:

                if ent.name.startswith("pipe"):

                    if ent.rect.right < 0:
                        self.entity_list.remove(ent)

            for ent in self.entity_list:

                if ent.name.startswith("pipe"):

                    if self.player.rect.colliderect(ent.rect):
                        return self.score

            if self.player.rect.bottom >= WINDOW_HEIGHT:
                return self.score

            if self.player.rect.top <= 0:
                return self.score

            for ent in self.entity_list:

                if ent.name == "pipe_bottom":

                    if hasattr(ent, "counted"):

                        if ent.rect.right < self.player.rect.left and not ent.counted:
                            ent.counted = True
                            self.score += 1

            self.window.fill((0, 0, 0))

            for ent in self.entity_list:
                self.window.blit(ent.surf, ent.rect)

            text = self.font.render(
                str(self.score),
                True,
                (255, 255, 255)
            )

            self.window.blit(text, (20, 20))

            pygame.display.flip()

            clock.tick(60)