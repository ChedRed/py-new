import pygame
import random
from player import Player
from level import *
from snake import Snake


pygame.init()

game_width = 650
game_height = 750

screen = pygame.display.set_mode((game_width, game_height))
clock = pygame.time.Clock()
running = True

player=Player()


platforms=[]
ladders=[]
snakes=[]

snake_spawn_timer_max=random.randint(90,200)
snake_spawn_timer=snake_spawn_timer_max

current_level=1

font=pygame.font.SysFont("default",60)
level=font.render(f"Level {current_level}",True,(255,100,0))
next_level_text=font.render("Press l for next level", False, (150,80,120))
restart_text=font.render("Press r to reset!", True, (0,0,250))
game_over_text=font.render("You Dyed. Goodbye! ",False, (250,0,0))
game_over_text2=font.render("Have a nice day...!",True,(162,48,80))
lives_text=font.render(f"You have {player.lives} lives left",True,(0,0,30))

def spawn_snakes():
    global snakes
    snakes.append(Snake(0,platforms[6].rect.y+1))

def start():
    global ladders
    global snakes
    global lives_text
    global current_level


    ladders=[]
    snakes=[]

    platforms.append(Platform(0,720,13))
    player.reset(0,platforms[0].rect.top)
    lives_text=font.render(f"You have {player.lives} lives left",True,(0,0,30))

    for i in range(3):
        platforms.append(Platform(100,620-(200*i),11))
        platforms.append(Platform(0,520-(200*i),11))

    for o in range(6):
        L=Ladder(random.randint(100,500), platforms[o].rect.y,5)

                while L.rect.collidelist(ladders)>-1:
            L=Ladder(random.randint(100,500), platforms[o].rect.y,5)
        ladders.append(L)


start()

# Main Loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        # Reset the level, for testing
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            start()

        if event.type == pygame.KEYUP and event.key == pygame.K_l:
            if player.has_won == True:
                current_level += 1
                level=font.render(f"Level {current_level}",True,(255,100,0))
                snake_spawn_timer_max-=80
                start()

    for p in platforms:
        p.update(screen)
    for l in ladders:
        l.update(screen)
    for s in snakes:
        s.update(screen,platforms)
        if s.rect.y >= game_height:
            snakes.remove(s)


    snake_spawn_timer-=1
    if snake_spawn_timer == 0:
        spawn_snakes()
        snake_spawn_timer=snake_spawn_timer_max


    keys=pygame.key.get_pressed()

    player.update(screen,keys,platforms,ladders,snakes)


    if player.grounded and player.rect.colliderect(platforms[-1]):
        player.win()


    if player.has_won:
        screen.blit(next_level_text,(10,10))

    if player.alive==False:
        lives_text=font.render(f"You have {player.lives} lives left",True,(0,0,30))

        if player.lives>0:

            screen.blit(restart_text,(20,20))

        if player.lives<=0:
            screen.blit(game_over_text, (0,30))
            screen.blit(game_over_text2, (50,60))
            current_level=1
            level=font.render(f"Level {current_level}",True,(255,100,0))
            snake_spawn_timer_max=300

    screen.blit(lives_text, (100,315))
    screen.blit(level, (0,0))

    pygame.display.flip()
    clock.tick(50)
    screen.fill((200,200,255))

pygame.quit()
