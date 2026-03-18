import pygame
from pygame.draw import *

pygame.init()

FPS = 30
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Зайчик")

# Цвета
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

def draw_body(surface, x, y, width, height, color):
    ellipse(surface, color, (x - width // 2, y - height // 2, width, height))

def draw_head(surface, x, y, size, color):
    circle(surface, color, (x, y), size // 2)

def draw_ear(surface, x, y, width, height, color):
    ellipse(surface, color, (x - width // 2, y - height // 2, width, height))

def draw_leg(surface, x, y, width, height, color):
    ellipse(surface, color, (x - width // 2, y - height // 2, width, height))

def draw_eye(surface, x, y, radius):
    circle(surface, WHITE, (x, y), radius)
    circle(surface, BLACK, (x, y), radius // 2)

def draw_nose(surface, x, y):
    circle(surface, BLACK, (x, y), 3)

def a(b, c, d, e, f, g):
    '''Рисует внутреннюю часть уха'''
    ellipse(b, g, (c - e//4, d - e//4, e//2, f))

def q(r, s, t, u, v, w):
    '''Рисует хвостик'''
    circle(r, w, (s, t), u)
    line(r, v, (s - 5, t), (s - 10, t - 5), 1)

screen.fill(WHITE)

draw_body(screen, 200, 220, 120, 90, LIGHT_GRAY)

draw_head(screen, 200, 150, 70, LIGHT_GRAY)

draw_ear(screen, 170, 100, 30, 90, DARK_GRAY)
draw_ear(screen, 230, 100, 30, 90, DARK_GRAY)

a(screen, 170, 100, 30, 20, LIGHT_GRAY)
a(screen, 230, 100, 30, 20, LIGHT_GRAY)

draw_eye(screen, 175, 140, 6)
draw_eye(screen, 225, 140, 6)

draw_nose(screen, 200, 165)

draw_leg(screen, 150, 200, 30, 40, DARK_GRAY)
draw_leg(screen, 250, 200, 30, 40, DARK_GRAY)
draw_leg(screen, 160, 280, 40, 50, DARK_GRAY)
draw_leg(screen, 240, 280, 40, 50, DARK_GRAY)

q(screen, 270, 220, 8, DARK_GRAY, BLACK)

pygame.display.update()

clock = pygame.time.Clock()
finished = False
while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True

pygame.quit()