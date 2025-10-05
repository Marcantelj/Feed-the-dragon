import pygame, random

# Initializes all pygame modules
pygame.init()

# Sets display surface WIDTH AND HEIGHT
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 400

# Creates the Display Screen using WINDOW_WIDTH X WINDOW_HEIGHT
display_screen = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
# Sets the application Icon to dragon_right png
pygame.display.set_icon(pygame.image.load("game/feedthedragon/Assets/dragon_right.png"))
pygame.display.set_caption("Feed the Dragon!")

# Sets FPS to 60
FPS = 60
# clock to manage game time and tick rate
clock = pygame.time.Clock()

# Const player lives
PLAYER_START_LIVES = 5
# Const player velocity change to make player move faster per tick
PLAYER_VELOCITY = 5
# Const coin starting velocity change to make coin move faster per tick
COIN_START_VELOCITY = 10
# Const aggregate for each time a player collects a coin
COIN_ACCELRATION = .5
# Const distance help spread the coin out further so that in does appear right on screen 
BUFFER_DISTANCE = 100

# Score for when dragon collects the coin and is displayed on the display_surface 
score = 0
# Player lives is used as place holder for when player_lives is changed and no longer a const PLAYER_START_LIVES
player_lives = PLAYER_START_LIVES
# Coin velocity is used as place holder for when coin_velocity is changed and no longer a const COIN_START_VELOCITY
coin_velocity = COIN_START_VELOCITY

# Sets color for all items in program that need these const valuse
GREEN = (0,255,0)
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
YELLOW = (255,255,0)


# Sets font title_font being AttackGraffiti and 64px
title_font = pygame.font.Font('game/feedthedragon/Assets/AttackGraffiti.ttf', 64)
# Sets font "font" being AttackGraffiti and 32px
font = pygame.font.Font('game/feedthedragon/Assets/AttackGraffiti.ttf', 32)

# Sets score_text for when it needs to be blitted on display_screen
score_text = font.render(f"Score: {score}", 1, YELLOW, None)
score_rect = score_text.get_rect()
score_rect.center = (73, 20)

# Sets title_text for when it needs to be blitted on display_screen
title_text = font.render("Feed the Dragon!", 1, GREEN, None)
title_rect = title_text.get_rect()
title_rect.center = (WINDOW_WIDTH//2, 20)

# Sets players_lives_text for when it needs to be blitted on display_screen
player_lives_text = font.render(f'Lives: {player_lives}',1,RED, None)
player_lives_rect = player_lives_text.get_rect()
player_lives_rect.topright = (WINDOW_WIDTH - 20, 4)

# Sets game_over_text for when it needs to be blitted on display_screen
game_over_text = title_font.render("GAME OVER", 1, RED, None)
game_over_rect = game_over_text.get_rect()
game_over_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2)

# Sets continue_text for when it needs to be blitted on display_screen
continue_text = font.render("Press any key to play again", 1, GREEN, None)
continue_rect = continue_text.get_rect()
continue_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 50)

# Sets backgound music to ftd_background_music.wav, sets volume to 0.2 out of 1.0 and Loops music
pygame.mixer.music.load("game/feedthedragon/Assets/ftd_background_music.wav")
pygame.mixer.music.set_volume(.2)
pygame.mixer.music.play(-1,0.0)
# Sets miss_sound to miss_sound.wav, sets volume to 0.2 out of 1.0. Used for when coin is missed
miss_sound = pygame.mixer.Sound("game/feedthedragon/Assets/miss_sound.wav")
pygame.mixer.Sound.set_volume(miss_sound,0.2)
# Sets coin_sound to coin_sound.wav, sets volume to 0.2 out of 1.0. Used for when coin is missed
coin_sound = pygame.mixer.Sound("game/feedthedragon/Assets/coin_sound.wav")
pygame.mixer.Sound.set_volume(coin_sound,0.2)

#Sets images for blitting
    # Background image - stone background used as fill for game reset.
background = pygame.image.load("game/feedthedragon/Assets/stone_background.jpg")
    # Dragon - right dragon used as player indicator on display screen
dragon_right = pygame.image.load("game/feedthedragon/Assets/dragon_right.png")
dragon_rect = dragon_right.get_rect()
dragon_rect.center = (42,WINDOW_HEIGHT//2)

    # Coin - coin_image used as player indicator on display screen
coin_image = pygame.image.load("game/feedthedragon/Assets/coin.png")
coin_rect = coin_image.get_rect()
coin_rect.x = WINDOW_WIDTH + BUFFER_DISTANCE
coin_rect.y = random.randint(40, WINDOW_HEIGHT - 32)

# Game Loop
running = True # While true game loop is running
while running:
    #Checks events and gets events
    for event in pygame.event.get():
        # checks if event type is quit and quits the game
        if event.type == pygame.QUIT:
            running = False

    # When lives hits 0 end game and we are resetting all game presets
    if player_lives == 0:
        # When screen is pause resets background, HUD, score_text, title_text, player_lives, game_over_text and continue_text
        # removes dragon from display screen
        display_screen.blit(background,(0,0))
        pygame.draw.rect(display_screen,(100,100,100),(0,0,WINDOW_WIDTH,40),100)
        display_screen.blit(score_text,score_rect)
        display_screen.blit(title_text,title_rect)
        display_screen.blit(player_lives_text,player_lives_rect)
        display_screen.blit(game_over_text,game_over_rect)
        display_screen.blit(continue_text,continue_rect)
        pygame.display.update()
        # Pause game until player input with key then reset game
        pygame.mixer.music.stop() # stops background_music
        is_paused = True # while True game is pause until user inputs a keydown
        while is_paused: # game is paused
            for event in pygame.event.get(): # get all events 
                if event.type == pygame.KEYDOWN: # if event type is key stroke down the we reset game
                    score = 0 # score goes back to 0
                    player_lives = PLAYER_START_LIVES # player_lives reset to the const PLAYER_START_LIVES
                    dragon_rect.y = WINDOW_HEIGHT//2 # player position on display_screen is reset to the WINDOW_HEIGHT//2
                    coin_velocity = COIN_START_VELOCITY # coin_velocity is reset back to its preset value
                    pygame.mixer.music.play(-1,0.0) # we replay music again and loop it
                    is_paused = False # exit out of entire loop back to the inital starting game loop 
                if event.type == pygame.QUIT: # if user wants to quit it will exit out of this current loop and the game loop
                    is_paused = False
                    running = False

    # Sets display surface to the value of the background image at coordinate 0,0
    display_screen.blit(background,(0,0))

    # Get keyboard inputs for movement and collision detection at end points on coordinate planes
        # keys is checking for if any key is pressed
    keys = pygame.key.get_pressed()
        # We look for if w or up arrow key is pressed and set a collision peramater so it stops at 40 px
    if (keys[pygame.K_w] or keys[pygame.K_UP]) and dragon_rect.top > 40:
        dragon_rect.y -= PLAYER_VELOCITY # changes velocity of dragon/player image
        # We look for if w or down arrow key is pressed and set a collision peramater so it stops at WINDOW_HEIGHT - 5
    if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and dragon_rect.bottom < WINDOW_HEIGHT - 5:
        dragon_rect.y += PLAYER_VELOCITY # changes velocity of dragon/player image

    # dragon and coin collision detected 
    if dragon_rect.colliderect(coin_rect):
        coin_sound.play() # plays coin_sound
        score += 1 # value of score + 1 
        coin_velocity += COIN_ACCELRATION # value of coin_velocity  += constant coin_accelration
        coin_rect.x = WINDOW_WIDTH + BUFFER_DISTANCE # Resets coin_rect.x back to its starting place
        coin_rect.y = random.randint(40, WINDOW_HEIGHT - 32) # Resets coin_rect.y back to its starting place

    # Missed coin, plays sound, - 1 life, updates text, and creates a new coin
    if coin_rect.x < 0: # if coin is past 0 on x-axis it is then counted as missed
        miss_sound.play() # play miss sound
        player_lives -= 1 # lives are decrease 
        coin_rect.x = WINDOW_WIDTH + BUFFER_DISTANCE # Resets coin_rect.x back to its starting place
        coin_rect.y = random.randint(40, WINDOW_HEIGHT - 32) # Resets coin_rect.y back to its starting place

     # Coin movement when game is looping
    else: 
        coin_rect.x -= coin_velocity

    # Update HUD text for when score is added or life is lost
    score_text = font.render(f"Score: {score}", 1, YELLOW, None)
    player_lives_text = font.render(f'Lives: {player_lives}',1,RED, None)

    # HUD 
    pygame.draw.rect(display_screen,(100,100,100),(0,0,WINDOW_WIDTH,40),100)

    # All on screen HUD text and new positions per tick
    display_screen.blit(score_text,score_rect)
    display_screen.blit(title_text,title_rect)
    display_screen.blit(player_lives_text,player_lives_rect)
    
    # Displays Dragon image on screen with new position per tick
    display_screen.blit(dragon_right,dragon_rect)

    # Displays Coin image on screen with new position per tick
    display_screen.blit(coin_image,coin_rect)

    # Updates display with new blits
    pygame.display.update()

    # Game tick is currently set to cost FPS
    clock.tick(FPS)

# Exits game
pygame.quit()

