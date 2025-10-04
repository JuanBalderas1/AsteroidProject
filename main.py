import pygame
from constants import *
from circleshape import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import *
import sys

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
    shots.containers = (shots, drawable, updatable)
    clock = pygame.time.Clock()
    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            new_shot = player.shoot()
            if new_shot:
                shots.add(new_shot)

        dt = clock.tick(60) / 1000.0
        updatable.update(dt)

        for s in list(shots):
            s.update(dt)

        for asteroid in list(asteroids):
            if player.collision(asteroid):
                print("Game over!")
                sys.exit()
            for new_shot in list(shots):
                if new_shot.collision(asteroid):
                    new_shot.kill()
                    asteroid.split()
                    break 

        screen.fill("black")
        for sprite in list(drawable):
            sprite.draw(screen)

        for s in list(shots):
            s.draw(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()
