import pygame 
import sys 
import random as r
class Player:
    def __init__(self, x, y):
        print("Player created!")
        self.image = pygame.image.load("assets/player.png")
        self.rect = self.image.get_rect(x=x, y=y)
        self.speed = r.randint(3,4)
        print(self.speed)
        print(self.rect)

    def update(self, keys, window_size, lose):
        if not lose:
            if keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
            if keys[pygame.K_RIGHT]:
                self.rect.x += self.speed
            if keys[pygame.K_DOWN]:
                self.rect.y += self.speed
            if keys[pygame.K_UP]:
                self.rect.y -= self.speed
                
            self.rect.clamp_ip(pygame.Rect(0, 0, window_size[0], window_size[1]))
            
class Zombie:
    def __init__(self, x, y):
        self.image = pygame.image.load("assets/zombie.png")
        self.rect = self.image.get_rect(x=x, y=y)
        self.speed = r.randint(2,3)
        print(self.speed)
    def update(self, player):
        if player.rect.x > self.rect.x:
            self.rect.x += self.speed
        if player.rect.x < self.rect.x:
            self.rect.x -= self.speed
        if player.rect.y > self.rect.y:
            self.rect.y += self.speed
        if player.rect.y < self.rect.y:
            self.rect.y -= self.speed
class gameover:
    def __init__(self):
        self.image = pygame.image.load("assets/gameover.png")
    


# Initialize Pygame 
pygame.init() 
print("Pygame init:", pygame.get_init())

# --- Configuration --- 
WINDOW_WIDTH = 1500 
WINDOW_HEIGHT = 1000 
FPS = 60 
BACKGROUND_COLOR = (0, 25, 30) # Dark blue-ish color 
lose = False

player = Player(1000, 50) 
zombie = Zombie(0, 0)

# Create the game window (display surface) 
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT)) 
pygame.display.set_caption('My Pygame Window') 

# Clock for controlling frame rate 
clock = pygame.time.Clock() 

# --- Main Game Loop --- 
running = True 
while running: 
    # 1. Handle events (user input) 
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            running = False # Exit the game loop 
    # 2. Game logic and processing (update positions, check collisions, etc.) 
    keys = pygame.key.get_pressed() 
    player.update(keys, (WINDOW_WIDTH, WINDOW_HEIGHT), lose)
    zombie.update(player)

    if player.rect.colliderect(zombie.rect):
        lose = True
        BACKGROUND_COLOR = (255, 0, 0)

    # 3. Drawing (rendering) 
    window.fill(BACKGROUND_COLOR) # Fill the window with a background color 
    window.blit(zombie.image, zombie.rect) 
    window.blit(player.image, player.rect) 

    # Update the display to show the new frame 
    pygame.display.update() 

    # Control the frame rate 
    clock.tick(FPS) 

# --- Quit Pygame --- 
pygame.quit() 
sys.exit()
