# Model

import pygame, random

pygame.init()

# Widow demensions
WINDOW_WIDTH = 945
WINDOW_HEIGHT = 600

# Display screen, caption, icon
display_screen = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
pygame.display.set_caption('Catch the Clown')
display_icon = pygame.image.load('game/Catch the Clown/assets/clown.png')
pygame.display.set_icon(display_icon)

# FPS and Clock
FPS = 60
clock = pygame.time.Clock()

# Set Game Values
STARTING_PLAYER_LIVES = 5
CLOWN_STARTING_VELOCITY = 5
CLOWN_ACCELERATION = .5

score = 0
player_lives = STARTING_PLAYER_LIVES
clown_velocity = CLOWN_STARTING_VELOCITY

# Change in direction -1 being left for dx and up for dy AND 1 being right for dx and 1 being down for dy
clown_dx = random.choice([-1,1])
clown_dy = random.choice([-1,1])

# Set colors
BLUE = (1,175,209)
YELLOW = (248,231,28)
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,45,45)

# Game Title Text
font = pygame.font.Font('game/Catch the Clown/assets/Franxurter.ttf', 32)
title_text = font.render('Catch the Clown', 1, BLACK, None)
title_rect = title_text.get_rect()
title_rect.topleft = (120,0)
# Game Score Text
score_text = font.render(f'Score: {score}', 1, YELLOW, None)
score_text_rect = score_text.get_rect()
score_text_rect.topright = (WINDOW_WIDTH//2 + 130,0)
# Game Title Text
lives_text = font.render(f'Lives: {player_lives}', 1, RED, None)
lives_text_rect = lives_text.get_rect()
lives_text_rect.topright = (940,0)

# Sets game_over_text for when it needs to be blitted on display_screen
game_over_text = font.render("GAME OVER", 1, RED, None)
game_over_rect = game_over_text.get_rect()
game_over_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2)

# Sets continue_text for when it needs to be blitted on display_screen
continue_text = font.render("Click to start again", 1, BLACK, None)
continue_rect = continue_text.get_rect()
continue_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 35)

# Background Music
pygame.mixer.music.load('game/Catch the Clown/assets/ctc_background_music.wav')
pygame.mixer.music.play(-1,0)
pygame.mixer.music.set_volume(.2)

# Load Sounds 
click_sound = pygame.mixer.Sound('game/Catch the Clown/assets/click_sound.wav')
click_sound.set_volume(0.2)
miss_sound = pygame.mixer.Sound('game/Catch the Clown/assets/miss_sound.wav')
miss_sound.set_volume(0.2)

# Set Images
background_image = pygame.image.load('game/Catch the Clown/assets/background.png')
background_rect = background_image.get_rect()
background_rect.topleft = (0,0)

clown_image = pygame.image.load('game/Catch the clown/assets/clown.png')
clown_rect = clown_image.get_rect()
clown_rect.center = (WINDOW_WIDTH//2,WINDOW_HEIGHT//2)

cursor_cross = pygame.cursors.broken_x
pygame.mouse.set_cursor(cursor_cross)

running = True
while running:
    # Control 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos[0], event.pos[1]
            if clown_rect.collidepoint(mouse_x,mouse_y):
                click_sound.play()
                score += 1
                clown_velocity += CLOWN_ACCELERATION
                # Move clown again and checks for same 
                previous_dx = clown_dx
                previous_dy = clown_dy
                while(previous_dx == clown_dx and previous_dy == clown_dy):
                    clown_dx = random.choice([-1,1])
                    clown_dy = random.choice([-1,1])                    

            else: 
                miss_sound.play()
                player_lives -= 1
    
    # Game Over check and loop
    if player_lives == 0:
        pygame.mixer.music.pause()
        # update the score and lives

        # Blit background image
        display_screen.blit(background_image,background_rect)

        # Game Over Hud
        pygame.draw.rect(display_screen,WHITE,(240,210,450,150), 100)
        pygame.draw.rect(display_screen,BLACK,(240,210,450,150), 3)
        
        # HUD Text Blits to screen
        score_text = font.render(f'Score: {score}', 1, YELLOW, None)
        lives_text = font.render(f'Lives: {player_lives}', 1, RED, None)
        display_screen.blit(title_text,title_rect)
        display_screen.blit(score_text,score_text_rect)
        display_screen.blit(lives_text,lives_text_rect)
        display_screen.blit(continue_text,continue_rect)
        display_screen.blit(game_over_text,game_over_rect)

        # Image Blits
        display_screen.blit(clown_image,(1000,1000))
        pygame.display.update()

        # Game over loop
        game_over = True
        while game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = False
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        game_over = False
                        running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    score = 0
                    player_lives = STARTING_PLAYER_LIVES
                    clown_velocity = CLOWN_STARTING_VELOCITY
                    clown_rect.x,clown_rect.y = WINDOW_WIDTH//2, WINDOW_HEIGHT//2
                    pygame.mixer.music.play(-1,0.0)
                    game_over = False


    # Clown_rect movement on x and y axis by the change of clown_dx and dy * clown_velocity.
    clown_rect.x += clown_dx * clown_velocity
    clown_rect.y += clown_dy * clown_velocity

    # if clown reaches points on screen we change clown_dx and dy to opposite so clown can bounce back
    if clown_rect.left <= 0 or clown_rect.right >= WINDOW_WIDTH:
        clown_dx = -1 * clown_dx
    if clown_rect.top <= 0 or clown_rect.bottom >= WINDOW_HEIGHT:
        clown_dy = -1 * clown_dy
    
    
    if clown_rect.top < -5:
        clown_rect.top = 10
    if clown_rect.right >= WINDOW_WIDTH + 5:
        clown_rect.right = WINDOW_WIDTH - 10
    if clown_rect.bottom >= WINDOW_HEIGHT + 5:
        clown_rect.bottom = WINDOW_HEIGHT - 10
    if clown_rect.left < -5:
        clown_rect.left = 5
        

    # update the score and lives
    score_text = font.render(f'Score: {score}', 1, YELLOW, None)
    lives_text = font.render(f'Lives: {player_lives}', 1, RED, None)

    # View 
    # Blit background image
    display_screen.blit(background_image,background_rect)

    # HUD Text Blits to screen
    display_screen.blit(title_text,title_rect)
    display_screen.blit(score_text,score_text_rect)
    display_screen.blit(lives_text,lives_text_rect)

    # Image Blits
    display_screen.blit(clown_image,clown_rect)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()