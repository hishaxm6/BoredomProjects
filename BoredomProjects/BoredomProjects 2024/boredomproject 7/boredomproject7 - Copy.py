import pygame
import os

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Geometry Dash Copy')
WHITE = (255,255,255)
BLACK = (0, 0, 0)
FPS = 60
clock = pygame.time.Clock()
font = pygame.font.Font('Kenney_Mini_Square.ttf', 55)
high_score_file = 'high_score.txt'

def load_high_score():
    if os.path.exists(high_score_file):
        with open(high_score_file, 'r') as file:
            return int(file.read())
    else:
        return 0

def save_high_score(high_score):
    with open(high_score_file, 'w') as file:
        file.write(str(high_score))

class Player:
    def __init__(self):
        self.image = pygame.image.load('player.png')
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = 100
        self.y = SCREEN_HEIGHT - self.height - 100
        self.velocity_y = 0
        self.jump_strength = 15
        self.gravity = 1
        self.jumping = False
    
    def jump(self):
        if not self.jumping:
            self.velocity_y = -self.jump_strength
            self.jumping = True

    def update(self):
        self.velocity_y += self.gravity
        self.y += self.velocity_y

        if self.y >= SCREEN_HEIGHT - self.height - 100:
            self.y = SCREEN_HEIGHT - self.height - 100
            self.jumping = False
     
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

class Obstacle:
    def __init__(self):
        self.image = pygame.image.load('obstacle.png')
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = SCREEN_WIDTH
        self.y = SCREEN_HEIGHT - self.height - 100
        self.velocity_x = -10
    
    def update(self):
        self.x += self.velocity_x

        if self.x < -self.height:
            self.x = SCREEN_WIDTH
            self.height = self.image.get_height()
            self.y = SCREEN_HEIGHT - self.height - 100
    
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
    
    def collide(self, player):
        return (player.x + player.width > self.x and
                player.x < self.x + self.width and
                player.y + player.height > self.y)
    
def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect()
    textrect.center = (x, y)
    surface.blit(textobj, textrect)

def main():

    player = Player()
    obstacle = Obstacle()
    score = 0
    high_score = load_high_score()
    run = True
    
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.jump()
    
        player.update()
        obstacle.update()
        score += 1

        if obstacle.collide(player):
            print('Collison detected!')
            if score > high_score:
                high_score = score
                save_high_score(high_score)
            
            draw_text('Game Over!', font, BLACK, screen, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
            draw_text(f'Final Score: {score}', font, BLACK, screen, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
            draw_text(f'High Score: {high_score}', font, BLACK, screen, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)
            pygame.display.update()
            pygame.time.wait(3000)
            
            run = False
        
        screen.fill(WHITE)

        draw_text(f'Score: {score}', font, BLACK, screen, SCREEN_WIDTH // 2, 50)
        
        player.draw(screen)
        obstacle.draw(screen)
    
        pygame.display.update()

        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__":
    main()