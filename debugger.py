
import pygame
import random
import math
import array

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Explorer")

clock = pygame.time.Clock()

player = pygame.Rect(375, 500, 50, 50)

font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont("Arial", 20)

stars = []
asteroids = []

score = 0
high_score = 0
lives = 3
health = 10

frozen = False
game_over = False
game_won = False

class Button:
    def __init__(self, x, y, w, h, color):
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)

Button = Button(300, 300, 200, 40, "white")

restart_text = small_font.render("Restart", True, "black")

sample_rate = 44100
duration = 0.12
frequency = 880

sound_data = array.array("h")

for i in range(int(sample_rate * duration)):
    fade = 1 - (i / (sample_rate * duration))
    sample = int(10000 * fade * math.sin(2 * math.pi * frequency * i / sample_rate))
    sound_data.append(sample)

star_sound = pygame.mixer.Sound(buffer=sound_data)

def restart():
    global score, lives, health
    global game_over, game_won, frozen
    global stars, asteroids

    score = 0
    lives = 3
    health = 10

    game_over = False
    game_won = False
    frozen = False

    stars.clear()
    asteroids.clear()

    player.x = 375
    player.y = 500

class Asteroid:
    def __init__(self):
        self.width = random.randint(10, 40)
        self.height = random.randint(10, 40)

        self.rect = pygame.Rect(
            random.randint(0, WIDTH - self.width),
            0,
            self.width,
            self.height
        )

        self.speed = random.randint(3, 7)

        if self.width < 17 and self.height < 17:
            self.size = "small"
            self.damage = 5
        elif self.width > 30 and self.height > 30:
            self.size = "big"
            self.damage = 1
        else:
            self.size = "medium"
            self.damage = 1

    def draw(self):
        pygame.draw.rect(screen, (150, 150, 150), self.rect)

    def update(self):
        self.rect.y += self.speed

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
                restart()

    if not frozen:

        screen.fill((10, 10, 40))

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= 5

        if keys[pygame.K_RIGHT]:
            player.x += 5

        player.x = max(0, min(WIDTH - player.width, player.x))
        player.y = max(0, min(HEIGHT - player.height, player.y))

        if random.randint(1, 30) == 1:
            star = pygame.Rect(random.randint(0, WIDTH - 20), 0, 20, 20)
            stars.append(star)

        if random.randint(1, 40) == 1:
            asteroids.append(Asteroid())

        for asteroid in asteroids[:]:

            asteroid.update()
            asteroid.draw()

            if player.colliderect(asteroid.rect):

                if asteroid.size == "small":
                    health -= asteroid.damage
                    print("Small asteroid!")

                elif asteroid.size == "medium":
                    lives -= asteroid.damage
                    print("Medium asteroid!")

                elif asteroid.size == "big":
                    lives -= asteroid.damage
                    health -= 5
                    print("Big asteroid!")

                asteroids.remove(asteroid)

            elif asteroid.rect.y > HEIGHT:
                asteroids.remove(asteroid)

        for star in stars[:]:

            star.y += 4

            pygame.draw.circle(screen, (255, 255, 0), star.center, 10)

            if player.colliderect(star):

                score += 1
                star_sound.play()

                stars.remove(star)

                if score > high_score:
                    high_score = score

            elif star.y > HEIGHT:
                stars.remove(star)

        pygame.draw.rect(screen, (0, 200, 255), player)

        score_text = font.render("Score: " + str(score), True, (255, 255, 255))
        high_text = font.render("High Score: " + str(high_score), True, (255, 215, 0))
        lives_text = font.render("Lives: " + str(lives), True, (255, 100, 100))
        health_text = font.render("Health: " + str(health), True, (100, 255, 100))

        screen.blit(score_text, (10, 10))
        screen.blit(high_text, (10, 45))
        screen.blit(lives_text, (10, 80))
        screen.blit(health_text, (10, 115))

        if lives <= 0 or health <= 0:
            game_over = True

        if score >= 10:
            game_won = True

        if game_over:

            game_over_text = font.render("YOU LOST", True, (255, 0, 0))
            screen.blit(game_over_text, (300, 250))

            Button.draw()
            screen.blit(restart_text, (365, 310))

            frozen = True

        if game_won:

            game_won_text = font.render("YOU WIN!", True, (0, 255, 0))
            screen.blit(game_won_text, (300, 250))

            Button.draw()
            screen.blit(restart_text, (365, 310))

            frozen = True

        pygame.display.update()

    clock.tick(60)

pygame.quit()
