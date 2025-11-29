import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

x, y = 100, 100
x_circle, y_circle = 300, 300
paused = False
score = 0
best_score = 0

font = pygame.font.Font(None, 55)

snake = [[100, 100]]  
direction = [0, 0]     
#            x  y
while running:
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not paused:
        if keys[pygame.K_RIGHT]:
            direction = [10, 0]
        if keys[pygame.K_LEFT]:
            direction = [-10, 0]
        if keys[pygame.K_UP]:
            direction = [0, -10]
        if keys[pygame.K_DOWN]:
            direction = [0, 10]

        x += direction[0]
        y += direction[1]

        snake.insert(0, [x, y])

        if abs(x - x_circle) < 40 and abs(y - y_circle) < 40:
            x_circle = random.randint(55, 1260)
            y_circle = random.randint(55, 700)
            score += 10
        else:
            snake.pop()   

    
    screen.fill("black")

    
    screen.blit(font.render(f"Score: {score}", True, "white"), (0, 0))
    screen.blit(font.render(f"Best Score: {best_score}", True, "white"), (900, 0))

   
    if x < 0 or y < 0 or x > 1280 or y > 720:
        paused = True

    if paused and keys[pygame.K_RETURN]:
        if score>best_score:
            best_score=score
        x, y = 100, 100
        snake = [[100, 100]]
        x_circle, y_circle = 300, 300
        score = 0
        paused = False
        direction = [0, 0]

    
    for segment in snake:
        pygame.draw.rect(screen, "blue", (segment[0], segment[1], 50, 50))

    
    pygame.draw.circle(screen, "red", (x_circle, y_circle), 20)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
