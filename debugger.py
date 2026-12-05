import pygame
import random
import time

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Explorer")

clock = pygame.time.Clock()
frozen = False
player = pygame.Rect(375, 500, 50, 50)
font = pygame.font.SysFont("Arial",20)
text=font.render("Restart",True,"black")
class button():
    def __init__(self, x, y,w,h,color):
            self.x = x
            self.y = y
            self.w = w
            self.h = h
            self.color = color
            self.rect = pygame.Rect(int(self.x), int(self.y),int(self.w), int(self.h))
    def draw(self):
        pygame.draw.rect(
            screen,
            self.color,
            self.rect
        )
Button=button(300, 300, 200, 40, "white")

stars = []
asteroids = []

score = 0
game_over = False
game_won = False
font = pygame.font.SysFont(None, 36)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if not frozen and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.y -= 50
        if frozen and event.type == pygame.MOUSEBUTTONDOWN:
            if Button.rect.collidepoint(event.pos):
                print("frozen")
                game_over = False
                game_won = False
                score = 0
                asteroids = []
                frozen = False

    if not frozen:
        screen.fill((10, 10, 40))

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= 5

        if keys[pygame.K_RIGHT]:
            player.x += 5


        if random.randint(1, 30) == 1:
            star = pygame.Rect(random.randint(0, WIDTH), 0, 20, 20)
            stars.append(star)


        if random.randint(1, 40) == 1:
            asteroid = pygame.Rect(random.randint(0, WIDTH), 0, 40, 40)
            asteroids.append(asteroid)


        for star in stars[:]:
            star.y += 4
            pygame.draw.circle(screen, (255, 255, 0), star.center, 10)

            if player.colliderect(star):
                score += 1
                stars.remove(star)


        for asteroid in asteroids:
            asteroid.y += 5
            pygame.draw.rect(screen, (150, 150, 150), asteroid)

            if player.colliderect(asteroid):
                game_over = True


        pygame.draw.rect(screen, (0, 200, 255), player)


        score_text = font.render("Score: " + str(score), True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        if score == 10:
            game_won = True

        if game_over:
            game_over_text = font.render("YOU LOST", True, (255, 0, 0))
            screen.blit(game_over_text, (300, 250))
            Button.draw()
            screen.blit(text,(300,300))
            frozen = True

        if game_won:
            game_won_text = font.render("YOU Win", True, (255, 0, 0))
            screen.blit(game_won_text, (300, 250))
            Button.draw()
            screen.blit(text,(300,300))
            frozen = True


        pygame.display.update()

    clock.tick(60)

pygame.quit()
