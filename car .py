import pygame
import random

pygame.init()

# Lwan
BYED = (30, 30, 30)
BYAD = (255, 255, 255)
HMER = (255, 0, 0)
ZER9 = (255, 255, 0)
KHDAR = (0, 255, 0)
GRIS = (100, 100, 100)

W = 400
H = 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Siba9 Tomobilat - Omar")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

def l3ab():
    # Tomobil dyalek
    player_x = 175
    player_y = 500
    player_w = 50
    player_h = 80
    vitesse = 8

    # Tomobilat l3adow
    enemies = []
    for i in range(3):
        ex = random.choice([50, 175, 300])
        ey = random.randint(-600, -100)
        enemies.append([ex, ey])

    score = 0
    speed_enemy = 5
    khdam = True

    while khdam:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 25:
            player_x -= vitesse
        if keys[pygame.K_RIGHT] and player_x < 325:
            player_x += vitesse
        if keys[pygame.K_UP] and player_y > 0:
            player_y -= 5
        if keys[pygame.K_DOWN] and player_y < 520:
            player_y += 5

        # Hark l3adow
        for e in enemies:
            e[1] += speed_enemy
            if e[1] > H:
                e[1] = random.randint(-600, -100)
                e[0] = random.choice([50, 175, 300])
                score += 1
                if score % 5 == 0:
                    speed_enemy += 1

            # Ila tdarbti
            if player_x < e[0] + 50 and player_x + player_w > e[0] and player_y < e[1] + 80 and player_y + player_h > e[1]:
                khdam = False

        # Rassm
        screen.fill(BYED)
        # Tri9
        pygame.draw.rect(screen, GRIS, [25, 0, 350, H])
        # Lkhotot dyal tri9
        for y in range(0, H, 60):
            pygame.draw.rect(screen, BYAD, [195, y, 10, 30])

        # Tomobil dyalek - ZER9
        pygame.draw.rect(screen, ZER9, [player_x, player_y, player_w, player_h])
        pygame.draw.rect(screen, BYED, [player_x+5, player_y+10, 40, 20])
        pygame.draw.rect(screen, BYED, [player_x+5, player_y+50, 40, 20])

        # L3adow - HMER
        for e in enemies:
            pygame.draw.rect(screen, HMER, [e[0], e[1], 50, 80])
            pygame.draw.rect(screen, BYED, [e[0]+5, e[1]+10, 40, 20])
            pygame.draw.rect(screen, BYED, [e[0]+5, e[1]+50, 40, 20])

        text = font.render("Score: " + str(score), True, BYAD)
        screen.blit(text, [10, 10])
        pygame.display.update()
        clock.tick(60)

    screen.fill(BYED)
    text2 = font.render("Drabti! Score: " + str(score), True, BYAD)
    screen.blit(text2, [80, 280])
    pygame.display.update()
    pygame.time.wait(3000)
    pygame.quit()

l3ab()