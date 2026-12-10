import pygame
import time

pygame.init()
pygame.mixer.init()

touch = pygame.mixer.Sound("touch.mp3")
scoreup = pygame.mixer.Sound("scoreup.mp3")
win = pygame.mixer.Sound("win.mp3")
width = 700
height = 500

background = (180, 230, 225)
black = (0, 0, 0)
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Пинг-Понг")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, size_x=65, size_y=65):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self, up, down):
        keys = pygame.key.get_pressed()
        if keys[up] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[down] and self.rect.y < height - 100:
            self.rect.y += self.speed

player1 = Player("racket_n.png", 30, 200, 5, 30, 150)
player2 = Player("racket_n.png", 645, 200, 5, 30, 150)
ball = GameSprite("tennis_ball.png", 335, 235, 5, 30, 30)

score1 = 0
score2 = 0
game = True
speed_x = 5
speed_y = 5
finish = False

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                score1 = 0
                score2 = 0

                ball.rect.x = 235
                ball.rect.y = 235

                player1.rect.y = 175
                player2.rect.y = 175

                speed_x = 5
                speed_y = 5

                finish = False

    if not finish:
        window.fill(background)

        player1.update(pygame.K_w, pygame.K_s)
        player2.update(pygame.K_UP, pygame.K_DOWN)

        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if ball.rect.y <= 0 or ball.rect.y >= height - 30:
            speed_y = -speed_y

        if ball.rect.colliderect(player1.rect) and speed_x < 0:
            speed_x = -speed_x
            touch.play()

        if ball.rect.colliderect(player2.rect) and speed_x > 0:
            speed_x = -speed_x
            touch.play()

        if score1 >= 5:
            time.sleep(1)
            win.play()
            text = font.render("Player 1 wins!", True, black)
            window.blit(text, (230, 200))
            finish = True

        if score2 >= 5:
                    time.sleep(1)
                    win.play()
                    text = font.render("Player 2 wins!", True, black)
                    window.blit(text, (230, 200))
                    finish = True

        player1.reset()
        player2.reset()
        ball.reset()

        text1 = font.render(str(score1), True, black)
        text2 = font.render(str(score2), True, black)

        window.blit(text1, (250, 20))
        window.blit(text2, (450, 20))

        if ball.rect.x < 0:
            score2 += 1
            scoreup.play()
            ball.rect.x = 335
            ball.rect.y = 235
            speed_x = 5

        if ball.rect.x > width - 30:
            score1 += 1
            scoreup.play()
            ball.rect.x = 335
            ball.rect.y = 235
            speed_x = -5


    if finish:
        restart = font.render("Press R to restart", True, black)
        window.blit(restart, (200, 250))
    pygame.display.update()
    clock.tick(60)
