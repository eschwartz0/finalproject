import pygame

class Cell:
    def __init__(self, value, row, col, screen):
        self.value=value
        self.sketched_value=0
        self.row=row
        self.col=col
        self.screen=screen
        self.selected=False

    def set_cell_value(self, value):
        self.value=value

    def set_sketched_value(self, value):
        self.sketched_value=value

    def draw(self):
        x = self.col * 60
        y = self.row * 60
        rect = pygame.Rect(x, y, 60, 60)
        if self.selected:
            color = (255, 0, 0)
        else:
            color = (0, 0, 0)
        pygame.draw.rect(self.screen, color, rect, 1)
        #handles values and sketched values differently
        if self.value != 0:
            text = pygame.font.SysFont("arial", 30).render(str(self.value), True, (0, 0, 0))
            self.screen.blit(text,(x + 30- text.get_width() // 2, y + 30 - text.get_height() // 2)
            )
        elif self.sketched_value != 0:

            text = pygame.font.SysFont("arial", 20).render(str(self.sketched_value), True, (128, 128, 128))
            self.screen.blit(text, (x + 5, y + 5))
            #places the number in the corner