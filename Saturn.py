import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Saturn with Static Rings and Passing Meteor")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
SATURN_COLOR = (244, 226, 177)
STAR_COLOR = (255, 255, 255)

num_stars = 120
stars = []
for _ in range(num_stars):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    radius = random.randint(1, 2)
    speed = random.uniform(0.2, 1.0)
    stars.append([x, y, radius, speed])

def draw_stars(surface):
    for star in stars:
        pygame.draw.circle(surface, STAR_COLOR, (int(star[0]), int(star[1])), star[2])

def update_stars():
    for star in stars:
        star[1] += star[3]
        if star[1] > HEIGHT:
            star[0] = random.randint(0, WIDTH)
            star[1] = 0
            star[2] = random.randint(1, 2)
            star[3] = random.uniform(0.2, 1.0)

def draw_saturn(surface, x, y, radius):
    pygame.draw.circle(surface, SATURN_COLOR, (x, y), radius)

def draw_rings(surface, x, y, radius):
    offset_y = 40
    for i in range(6):
        ring_radius_x = radius + 20 + i * 10
        ring_radius_y = ring_radius_x // 4
        alpha = max(20, 120 - i * 15)
        color = (255, 250, 205, alpha)
        ring_surface = pygame.Surface((ring_radius_x * 2, ring_radius_x * 2), pygame.SRCALPHA)
        pygame.draw.ellipse(ring_surface, color, (0, ring_radius_x // 2, ring_radius_x * 2, ring_radius_y * 2), width=8)
        rect = ring_surface.get_rect(center=(x, y + offset_y))
        surface.blit(ring_surface, rect)

def draw_meteor(surface, pos, angle):
    x, y = pos
    meteor_surf = pygame.Surface((60, 60), pygame.SRCALPHA)
    points = [
        (30, 10),
        (45, 15),
        (55, 25),
        (50, 40),
        (40, 45),
        (25, 40),
        (20, 25),
        (25, 15),
    ]
    colors = [
        (255, 165, 0),
        (255, 140, 0),
        (255, 69, 0),
    ]
    for i, color in enumerate(colors):
        scale = 1 - i * 0.15
        scaled = [(30 + (px - 30) * scale, 30 + (py - 30) * scale) for px, py in points]
        pygame.draw.polygon(meteor_surf, color, scaled)

    rotated = pygame.transform.rotate(meteor_surf, angle)
    rect = rotated.get_rect(center=(x, y))
    surface.blit(rotated, rect)

meteor_pos = [WIDTH + 50, HEIGHT // 2 - 50]
meteor_speed = [-5, 1.5]
meteor_angle = 0

def update_meteor():
    global meteor_angle
    meteor_pos[0] += meteor_speed[0]
    meteor_pos[1] += meteor_speed[1]
    meteor_angle += 5
    if meteor_angle >= 360:
        meteor_angle = 0
    if meteor_pos[0] < -50 or meteor_pos[1] > HEIGHT + 50:
        meteor_pos[0] = WIDTH + 50
        meteor_pos[1] = HEIGHT // 2 - 50
        meteor_angle = 0

# Saturn position & float settings
saturn_base_x = WIDTH // 2
saturn_base_y = HEIGHT // 2 + 50
saturn_radius = 80

float_amplitude_y = 10   # vertical movement
float_amplitude_x = 5    # horizontal movement
float_speed_y = 0.002    # slow vertical float
float_speed_x = 0.0015   # slow horizontal float

running = True
while running:
    clock.tick(60)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    update_stars()
    draw_stars(screen)

    # Smooth floating movement
    t = pygame.time.get_ticks()
    saturn_y = saturn_base_y + math.sin(t * float_speed_y) * float_amplitude_y
    saturn_x_offset = math.sin(t * float_speed_x) * float_amplitude_x
    current_saturn_x = saturn_base_x + saturn_x_offset

    draw_saturn(screen, int(current_saturn_x), int(saturn_y), saturn_radius)
    draw_rings(screen, int(current_saturn_x), int(saturn_y), saturn_radius)

    update_meteor()
    draw_meteor(screen, meteor_pos, meteor_angle)

    pygame.display.flip()

pygame.quit()
