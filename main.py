import pygame, sys, math

pygame.init()
screen = pygame.display.set_mode((900, 500))
clock = pygame.time.Clock()

ball = pygame.Vector2(450, 250)
velocity = pygame.Vector2(0, 0)

holes = [
    (30,30), (450,30), (870,30),
    (30,470), (450,470), (870,470)
]

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if e.type == pygame.MOUSEBUTTONDOWN:
            direction = pygame.Vector2(e.pos) - ball

            if direction.length():
                direction.normalize()
                velocity = direction * 10

    ball += velocity
    velocity *= 0.98

    if ball.x < 20 or ball.x > 880:
        velocity.x *= -1

    if ball.y < 20 or ball.y > 480:
        velocity.y *= -1

    screen.fill((20,110,50))

    for h in holes:
        pygame.draw.circle(screen, (20,20,20), h, 22)

    pygame.draw.circle(screen, (255,255,255),
                       (int(ball.x),int(ball.y)), 15)

    pygame.display.flip()
    clock.tick(60)