import pygame

import pygame.image

from code.Const import WINDOW_WIDTH, COLOR_BLUE, COLOR_PINK, C_WHITE, MENU_OPTION


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/6.png')
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer.music.load('asset/bgmusic.mp3')
        pygame.mixer.music.play(-1)
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(90, "Jump", COLOR_BLUE, ((WINDOW_WIDTH / 2), 70))
            self.menu_text(100, "Jump", COLOR_PINK, ((WINDOW_WIDTH / 2), 110))
            self.menu_text(20, "Pressione ENTER para JOGAR", C_WHITE, ((WINDOW_WIDTH / 2), 180))
            self.menu_text(20, "ESPAÇO - PULAR", C_WHITE, ((WINDOW_WIDTH / 2), 195))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(35, MENU_OPTION[i], COLOR_PINK, ((WINDOW_WIDTH / 2), 250 + 35 * i))

                else:
                    self.menu_text(35, MENU_OPTION[i], C_WHITE, ((WINDOW_WIDTH / 2), 250 + 35 * i))

            pygame.display.flip()
            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option += 1
                        else:
                            menu_option = 0
                    if event.key == pygame.K_UP:
                        if menu_option > 0:
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN:
                        return MENU_OPTION[menu_option]

    def menu_text(self, text_size: int, text_line: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text_line, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)
