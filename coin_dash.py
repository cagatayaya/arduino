import random
import sys

import pygame


WIDTH = 320
HEIGHT = 240
SCALE = 3
FPS = 60

PLAYER_SIZE = 10
ENEMY_SIZE = 10
COIN_SIZE = 6

PLAYER_SPEED = 2
ENEMY_SPEED = 1

BG_COLOR = (24, 24, 32)
PLAYER_COLOR = (80, 200, 120)
ENEMY_COLOR = (220, 80, 80)
COIN_COLOR = (240, 200, 60)
TEXT_COLOR = (240, 240, 240)


class Enemy:
    def __init__(self, rect, velocity):
        self.rect = rect
        self.velocity = velocity

    def update(self):
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]

        if self.rect.left < 0 or self.rect.right > WIDTH:
            self.velocity = (-self.velocity[0], self.velocity[1])
            self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        if self.rect.top < 0 or self.rect.bottom > HEIGHT:
            self.velocity = (self.velocity[0], -self.velocity[1])
            self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))


def random_coin():
    return pygame.Rect(
        random.randint(10, WIDTH - 10 - COIN_SIZE),
        random.randint(10, HEIGHT - 10 - COIN_SIZE),
        COIN_SIZE,
        COIN_SIZE,
    )


def random_enemy():
    rect = pygame.Rect(
        random.randint(20, WIDTH - 20 - ENEMY_SIZE),
        random.randint(20, HEIGHT - 20 - ENEMY_SIZE),
        ENEMY_SIZE,
        ENEMY_SIZE,
    )
    velocity = random.choice([(ENEMY_SPEED, ENEMY_SPEED), (ENEMY_SPEED, -ENEMY_SPEED)])
    return Enemy(rect, velocity)


def draw_text(surface, text, pos, font):
    image = font.render(text, True, TEXT_COLOR)
    surface.blit(image, pos)


def main():
    pygame.init()
    pygame.display.set_caption("Coin Dash (8-bit demo)")
    screen = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
    canvas = pygame.Surface((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 16)

    player = pygame.Rect(WIDTH // 2, HEIGHT // 2, PLAYER_SIZE, PLAYER_SIZE)
    coin = random_coin()
    enemies = [random_enemy() for _ in range(3)]
    score = 0
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                player.center = (WIDTH // 2, HEIGHT // 2)
                coin = random_coin()
                enemies = [random_enemy() for _ in range(3)]
                score = 0
                game_over = False

        keys = pygame.key.get_pressed()
        if not game_over:
            dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (
                keys[pygame.K_LEFT] or keys[pygame.K_a]
            )
            dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (
                keys[pygame.K_UP] or keys[pygame.K_w]
            )
            player.x += dx * PLAYER_SPEED
            player.y += dy * PLAYER_SPEED
            player.x = max(0, min(player.x, WIDTH - player.width))
            player.y = max(0, min(player.y, HEIGHT - player.height))

            if player.colliderect(coin):
                score += 1
                coin = random_coin()
                if score % 3 == 0:
                    enemies.append(random_enemy())

            for enemy in enemies:
                enemy.update()
                if player.colliderect(enemy.rect):
                    game_over = True

        canvas.fill(BG_COLOR)
        pygame.draw.rect(canvas, COIN_COLOR, coin)
        pygame.draw.rect(canvas, PLAYER_COLOR, player)
        for enemy in enemies:
            pygame.draw.rect(canvas, ENEMY_COLOR, enemy.rect)

        draw_text(canvas, f"Score: {score}", (6, 6), font)
        if game_over:
            draw_text(canvas, "Game Over! Press R to restart", (40, HEIGHT // 2 - 8), font)

        pygame.transform.scale(canvas, (WIDTH * SCALE, HEIGHT * SCALE), screen)
        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
