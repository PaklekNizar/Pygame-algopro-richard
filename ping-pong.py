import pygame
import random

# --- basic setup ---
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

clock = pygame.time.Clock()
running = True

# --- colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# --- game objects ---

# paddles
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
PADDLE_SPEED = 7

left_paddle = pygame.Rect(40, HEIGHT // 2 - PADDLE_HEIGHT // 2,
                          PADDLE_WIDTH, PADDLE_HEIGHT)
right_paddle = pygame.Rect(WIDTH - 40 - PADDLE_WIDTH,
                           HEIGHT // 2 - PADDLE_HEIGHT // 2,
                           PADDLE_WIDTH, PADDLE_HEIGHT)

# ball
BALL_SIZE = 20
ball = pygame.Rect(WIDTH // 2 - BALL_SIZE // 2,
                   HEIGHT // 2 - BALL_SIZE // 2,
                   BALL_SIZE, BALL_SIZE)

ball_speed_x = random.choice([-5, 5])
ball_speed_y = random.choice([-4, 4])

# score
left_score = 0
right_score = 0
font = pygame.font.SysFont(None, 60)

# --- helper to reset ball ---
def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH // 2, HEIGHT // 2)
    ball_speed_x = random.choice([-5, 5])
    ball_speed_y = random.choice([-4, 4])


# --- main loop ---
while running:
    # input / events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # movement - paddles
    keys = pygame.key.get_pressed()

    # left paddle: W / S
    if keys[pygame.K_w] and left_paddle.top > 0:
        left_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
        left_paddle.y += PADDLE_SPEED

    # right paddle: UP / DOWN
    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
        right_paddle.y += PADDLE_SPEED

    # movement - ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # wall collision (top/bottom)
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # paddle collision
    if ball.colliderect(left_paddle) and ball_speed_x < 0:
        ball_speed_x *= -1
    if ball.colliderect(right_paddle) and ball_speed_x > 0:
        ball_speed_x *= -1

    # scoring: ball goes past left or right
    if ball.left <= 0:
        right_score += 1
        reset_ball()
    if ball.right >= WIDTH:
        left_score += 1
        reset_ball()

    # drawing
    screen.fill(BLACK)

    # center line
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0),
                     (WIDTH // 2, HEIGHT), 2)

    # paddles and ball
    pygame.draw.rect(screen, WHITE, left_paddle)
    pygame.draw.rect(screen, WHITE, right_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)

    # scores
    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    screen.blit(left_text, (WIDTH // 4 - left_text.get_width() // 2, 20))
    screen.blit(right_text, (3 * WIDTH // 4 - right_text.get_width() // 2, 20))

    # update screen
    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()
    