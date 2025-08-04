import pygame
import random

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

def draw_meteor(surface, pos):
    x, y = pos
    points = [
        (x, y),
        (x + 15, y + 5),
        (x + 25, y + 15),
        (x + 20, y + 30),
        (x + 10, y + 35),
        (x - 5, y + 30),
        (x - 10, y + 15),
        (x - 5, y + 5),
    ]
    colors = [
        (255, 165, 0),
        (255, 140, 0),
        (255, 69, 0),
    ]
    for i, color in enumerate(colors):
        scale = 1 - i * 0.15
        scaled_points = [(x + (px - x) * scale, y + (py - y) * scale) for px, py in points]
        pygame.draw.polygon(surface, color, scaled_points)

meteor_pos = [WIDTH + 50, HEIGHT // 2 - 50]
meteor_speed = [-5, 1.5]

def update_meteor():
    meteor_pos[0] += meteor_speed[0]
    meteor_pos[1] += meteor_speed[1]
    if meteor_pos[0] < -50 or meteor_pos[1] > HEIGHT + 50:
        meteor_pos[0] = WIDTH + 50
        meteor_pos[1] = HEIGHT // 2 - 50

saturn_x, saturn_y = WIDTH // 2, HEIGHT // 2 + 50
saturn_radius = 80

running = True
while running:
    clock.tick(60)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    update_stars()
    draw_stars(screen)

    draw_saturn(screen, saturn_x, saturn_y, saturn_radius)
    draw_rings(screen, saturn_x, saturn_y, saturn_radius)

    update_meteor()
    draw_meteor(screen, meteor_pos)

    pygame.display.flip()

pygame.quit()
