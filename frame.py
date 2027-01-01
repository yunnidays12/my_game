import pygame
import sys

class Frame : 
    def __init__(self, WIDTH = 1920, HEIGHT = 1080, title = "미정"):
        self.WIDTH = WIDTH
        self.HEIGHT = HEIGHT
        self.title = title
        self.clock = pygame.time.Clock()
        self.running = True
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption(self.title)

    def set_title(self, title) :
        self.title = title
        pygame.display.set_caption(title)

    def print_text(self, font, text, size, color, x, y) :
        
        #text를 정의하는 문구
        text_surface = pygame.font.SysFont(font, size).render(text, True, color)
        #text를 딱 중간에 띄우게 하는 문구.
        text_rect = text_surface.get_rect(center = (x, y))
        self.screen.blit(text_surface, text_rect)

# 5. 메인 게임 루프

pygame.init()

frame = Frame(1280, 960, "공부하는 사람들")

while frame.running == True :

    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            frame.running = False

    frame.screen.fill((220, 220, 220))

    frame.print_text("malgungothic", "검역시작", 32, "black", frame.WIDTH // 2 , frame.HEIGHT // 2)
    frame.print_text("malgungothic", "너는 큰일이다.", 32, "black", frame.WIDTH // 2 + 30, frame.HEIGHT // 2 + 30)

    pygame.display.flip()
    frame.clock.tick(60)

pygame.quit()
sys.exit()