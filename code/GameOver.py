import pygame

from code.Const import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    COLOR_PINK,
    COLOR_BLUE,
    C_WHITE
)


class GameOver:

    def __init__(self, window, score):
        self.window = window
        self.score = score

    def run(self):

        title_font = pygame.font.SysFont(
            "Lucida Sans Typewriter",
            50,
            bold=True
        )

        score_font = pygame.font.SysFont(
            "Arial",
            32,
            bold=True
        )

        info_font = pygame.font.SysFont(
            "Arial",
            22
        )

        while True:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_RETURN:
                        return

            self.window.fill((15, 18, 35))

            # Título
            title = title_font.render(
                "GAME OVER",
                True,
                COLOR_PINK
            )

            # Score
            score = score_font.render(
                f"SCORE: {self.score}",
                True,
                COLOR_BLUE
            )

            # Mensagem
            info = info_font.render(
                "Pressione ENTER para voltar ao menu",
                True,
                C_WHITE
            )

            self.window.blit(
                title,
                title.get_rect(center=(WINDOW_WIDTH // 2, 90))
            )

            self.window.blit(
                score,
                score.get_rect(center=(WINDOW_WIDTH // 2, 170))
            )

            self.window.blit(
                info,
                info.get_rect(center=(WINDOW_WIDTH // 2, 250))
            )

            pygame.display.flip()