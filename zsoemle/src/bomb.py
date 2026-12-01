import pygame
import time

import config
from entity import Entity

class Bomb(Entity):
    def __init__(self, x, y, range, owner, frame = 1):
        Entity.__init__(self, x, y)
        self.range = range
        self.owner = owner
        self.frame = frame
        self.plant_time = time.time()
        self.elapsed_time = 0

    # returns True when bomb is exploded, otherwise returns false
    def update(self) -> bool:
        self.elapsed_time = time.time() - self.plant_time
        if self.elapsed_time >= config.BOMB_TIME_TO_EXPLODE:
            return True
        elif self.elapsed_time >= config.BOMB_SECONDS_TO_PHASE_THREE and self.frame < 3:
            self.frame += 1
        elif self.elapsed_time >= config.BOMB_SECONDS_TO_PHASE_TWO and self.frame < 2:
            self.frame += 1

        return False
    
    def delete(self):
        pass

    def draw(self, surface):
        image = pygame.image.load("./src/img/bomb/" + str(self.frame) + ".png").convert_alpha()
        scaled_image = pygame.transform.scale(image, (config.SIZE, config.SIZE))
        surface.blit(scaled_image, (self.x * config.SIZE, self.y * config.SIZE))