import pygame
from board import Board


def start_screen(screen):
    screen.fill((255, 255, 255))
    title_font = pygame.font.SysFont("arial", 60, bold=True)
    title = title_font.render("Sudoku", True, (0,0,0))
    screen.blit(title, (270 - title.get_width()//2, 100))

    font = pygame.font.SysFont("arial", 40)

    #difficulty options
    #easy
    easy_text = font.render("Easy", True, (0,200,0))
    easy_rect = easy_text.get_rect(center=(270,200))
    screen.blit(easy_text, easy_rect)
    pygame.draw.rect(screen, (0,0,0), easy_rect.inflate(20,10), 2)
    #medium
    medium_text = font.render("Medium", True, (200,200,0))
    medium_rect = medium_text.get_rect(center=(270,300))
    screen.blit(medium_text, medium_rect)
    pygame.draw.rect(screen, (0,0,0), medium_rect.inflate(20,10), 2)
    #hard
    hard_text = font.render("Hard", True, (200,0,0))
    hard_rect = hard_text.get_rect(center=(270,400))
    screen.blit(hard_text, hard_rect)
    pygame.draw.rect(screen, (0,0,0), hard_rect.inflate(20,10), 2)

    #exit button
    exit_rect    = pygame.Rect(220, 520, 100, 40)
    pygame.draw.rect(screen, (200,200,200), exit_rect)
    pygame.draw.rect(screen, (0,0,0), exit_rect, 2)

    small_font = pygame.font.SysFont("arial", 25)
    screen.blit(small_font.render("Exit", True, (0,0,0)), exit_rect.move(30,5))

    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if easy_rect.collidepoint(pos):   return 30
                if medium_rect.collidepoint(pos): return 40
                if hard_rect.collidepoint(pos):   return 50
                if exit_rect.collidepoint(pos):    return None
                #main uses these values to create the board with the proper difficulty


def game_loop(screen, difficulty):
    board = Board(540, 540, screen, difficulty=difficulty)

    reset_rect   = pygame.Rect(30, 550, 140, 40)
    restart_rect = pygame.Rect(200, 550, 140, 40)
    exit_rect    = pygame.Rect(370, 550, 140, 40)

    font = pygame.font.SysFont("arial", 25)
    running = True

    while running:
        screen.fill((255, 255, 255))
        board.draw()

        # Buttons
        pygame.draw.rect(screen, (200,200,200), reset_rect)
        pygame.draw.rect(screen, (0,0,0), reset_rect, 2)
        pygame.draw.rect(screen, (200,200,200), restart_rect)
        pygame.draw.rect(screen, (0,0,0), restart_rect, 2)
        pygame.draw.rect(screen, (200,200,200), exit_rect)
        pygame.draw.rect(screen, (0,0,0), exit_rect, 2)
        screen.blit(font.render("Reset", True, (0,0,0)),   reset_rect.move(40,5))
        screen.blit(font.render("Restart", True, (0,0,0)), restart_rect.move(40,5))
        screen.blit(font.render("Exit", True, (0,0,0)),    exit_rect.move(50,5))

        pygame.display.flip()

        # win check
        if board.is_full():
            result = end_screen(screen, board.check_board())
            if result == "restart":
                return "restart"
            else:
                return "exit"
        #button functionality
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                clicked = board.click(*pos)
                if clicked:
                    board.select(*clicked)

                if reset_rect.collidepoint(pos):
                    board.reset_to_original()
                elif restart_rect.collidepoint(pos):
                    return "restart"
                elif exit_rect.collidepoint(pos):
                    return "exit"


            elif event.type == pygame.KEYDOWN:
                #allows for WASD and arrow key movement
                if event.key == pygame.K_UP or event.key== pygame.K_w:
                    board.move_selection(1)
                elif event.key == pygame.K_DOWN or event.key== pygame.K_s:
                    board.move_selection(2)
                elif event.key == pygame.K_LEFT or event.key== pygame.K_a:
                    board.move_selection(3)
                elif event.key == pygame.K_RIGHT or event.key== pygame.K_d:
                    board.move_selection(4)
                #sketches values when numbers are pressed
                if event.key == pygame.K_1: board.sketch(1)
                if event.key == pygame.K_2: board.sketch(2)
                if event.key == pygame.K_3: board.sketch(3)
                if event.key == pygame.K_4: board.sketch(4)
                if event.key == pygame.K_5: board.sketch(5)
                if event.key == pygame.K_6: board.sketch(6)
                if event.key == pygame.K_7: board.sketch(7)
                if event.key == pygame.K_8: board.sketch(8)
                if event.key == pygame.K_9: board.sketch(9)
                #draws value when return key is pressed while sketched value is selected
                if event.key == pygame.K_RETURN and board.selected_cell:
                    if board.selected_cell.sketched_value != 0:
                        board.place_number(board.selected_cell.sketched_value)
                #clears selected cell value if backspace or delete key is pressed
                if event.key == pygame.K_BACKSPACE or event.key== pygame.K_DELETE:
                    board.clear()

def end_screen(screen, win):
    #sets message according to game result
    screen.fill((255,255,255))
    font = pygame.font.SysFont("arial", 60, bold=True)
    if win:
        msg = "You Won!"
    else:
        msg="Incorrect Solution"
    color=(0,0,0)
    text = font.render(msg, True, color)
    screen.blit(text, (270 - text.get_width()//2, 200))

    #restart and exit buttons
    restart_rect = pygame.Rect(150, 400, 100, 40)
    exit_rect    = pygame.Rect(300, 400, 100, 40)
    pygame.draw.rect(screen, (200,200,200), restart_rect)
    pygame.draw.rect(screen, (0,0,0), restart_rect, 2)
    pygame.draw.rect(screen, (200,200,200), exit_rect)
    pygame.draw.rect(screen, (0,0,0), exit_rect, 2)

    small_font = pygame.font.SysFont("arial", 25)
    screen.blit(small_font.render("Restart", True, (0,0,0)), restart_rect.move(15,5))
    screen.blit(small_font.render("Exit", True, (0,0,0)), exit_rect.move(25,5))

    pygame.display.flip()
    #event handling for buttons
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if restart_rect.collidepoint(pos): return "restart"
                if exit_rect.collidepoint(pos):    return "exit"

def main():
    #combines logic of all the screen functions
    pygame.init()
    screen = pygame.display.set_mode((540, 600))
    pygame.display.set_caption("Sudoku")

    while True:
        difficulty = start_screen(screen)
        #stops game if exit button is pressed
        if difficulty is None:
            break
        result = game_loop(screen, difficulty)
        #ends game unless restart is pressed, otherwise returns to the start screen
        if result == "restart":
            continue
        else:
            break

    pygame.quit()

if __name__ == "__main__":
    main()