from pygame.constants import K_RETURN

print("Rules dont touch the zombie. Keys left,up.right , down")
import pygame
import sys
import random as r
zombie_speed = r.randint(2,3)

class Player:
    def __init__(self, x, y):
        print("Player created!")
        self.image = pygame.image.load("assets/player.png")
        self.rect = self.image.get_rect(x=x, y=y)
        self.speed = r.randint(4,6)

        print(self.speed)
        print(self.rect)
    def update(self, keys, window_size, lose , zombie_speed):
        if not lose:
            # keys section
            # up down left right up key sections
            if keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
            if keys[pygame.K_RIGHT]:
                self.rect.x += self.speed

            if keys[pygame.K_DOWN]:
                self.rect.y += self.speed
            if keys[pygame.K_UP]:
                self.rect.y -= self.speed
            # w , a , s , d keys
            if keys[pygame.K_a]:
                self.rect.x -= self.speed
            if keys[pygame.K_d]:
                self.rect.x += self.speed
            if keys[pygame.K_s]:
                self.rect.y += self.speed
            if keys[pygame.K_w]:
                self.rect.y -= self.speed
            if keys[pygame.K_r]:
                self.speed = r.randint(4, 5)
                zombie_speed = r.randint(2,3)
            self.rect.clamp_ip(pygame.Rect(0, 0, window_size[0], window_size[1]))

class Zombie:
    def __init__(self, x, y ,  zombie_speed):

        self.image = pygame.image.load("assets/zombie.png")

        self.rect = self.image.get_rect(x=x, y=y)

        self.speed = r.randint(2,3)
        self.speed = zombie_speed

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
zombie = Zombie(0, 0 , zombie_speed)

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
    player.update(keys, (WINDOW_WIDTH, WINDOW_HEIGHT), lose , zombie_speed)
    zombie.update(player)
    if player.rect.colliderect(zombie.rect):

        player.rect.x = r.randint(0, 400)
        player.rect.y = r.randint(0 , 700)
        zombie.rect.x = 0
        zombie.rect.y = player.rect.y
        zombie_speed += 1

    # 3. Drawing (rendering)
    window.fill(BACKGROUND_COLOR) # Fill the window with a background color
    window.blit(zombie.image, zombie.rect)
    window.blit(player.image, player.rect)


    # Update the display to show the new frame
    pygame.display.update()

    # Control the frame rate
    clock.tick(FPS)
pygame.quit()
# --- Quit Pygame ---
sys.exit()