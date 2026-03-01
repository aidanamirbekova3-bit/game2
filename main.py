import pygame
import random

pygame.init()

# Параметры окна
WIDTH = 500
HEIGHT = 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Dodge game')

# Цвета
WHITE = (255, 180, 29)
RED = (0, 0, 0)
BLUE = (255, 255, 255)
BLACK = (0, 0, 0)

try:
    pygame.mixer.music.load("background_song1.mp3")  # Фоновая музыка
    pygame.mixer.music.play(-1)  # -1 = зациклено
except:
    print("⚠️ Звуковые файлы не найдены, игра запустится без звука")

try:
    background = pygame.image.load("background1.jpg")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except:
    print("⚠️ Фон не найден, используется белый экран")

# Игрок
player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - 80
player_speed = 7

# Враги
enemy_size = 50
enemy_speed = 4
enemies = []


# Таймер создания врагов
pygame.time.set_timer(pygame.USEREVENT, 700)

# Шрифт
font = pygame.font.SysFont('Arial', 28)

# Счет
score = 0

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.USEREVENT:
            enemy_x = random.randint(0, WIDTH - player_size)
            enemy_y = -enemy_size
            enemies.append([enemy_x, enemy_y])

    # Управление игроком
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # Движение врагов
    for enemy in enemies:
        enemy[1] += enemy_speed

    # Удаление врагов + увелечение скорости
    enemies = [e for e in enemies if e[1] < HEIGHT + 50]
    score += 1
    enemy_speed = 4 + score // 300

    # Проверка столкновения

    for enemy in enemies:
        if (player_x < enemy[0] + enemy_size and
            player_x + player_size > enemy[0] and
            player_y < enemy[1] + enemy_size and
            player_y + player_size > enemy[1]):
            running = False

    # Отрисовка
    window.blit(background, (0, 0))

    # игрок
    pygame.draw.rect(window, BLUE, [player_x, player_y, player_size, player_size])

    # враги
    for enemy in enemies:
        pygame.draw.rect(window, RED, (enemy[0], enemy[1], enemy_size, enemy_size))

    text = font.render(f'Счет {score}', True, BLACK)
    window.blit(text, [10, 10])

    pygame.display.flip()

pygame.quit()
