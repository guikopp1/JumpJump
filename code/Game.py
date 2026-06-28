import pygame

from code.Menu import Menu
from code.Level import Level
from code.Const import WINDOW_HEIGHT, WINDOW_WIDTH, MENU_OPTION
from code.GameOver import GameOver


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

    def run(self):
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()

            if menu_return in [MENU_OPTION[0]]:
                level = Level(self.window, 'Level1', menu_return)
                score = level.run()

                game_over = GameOver(self.window, score)
                game_over.run()

            elif menu_return == MENU_OPTION[4]:
                pygame.quit()
                quit()