import pygame, csv, os 
import config
from power_up import *
import random
from entity import Entity

class Block(Entity):
    def __init__(self, x, y):
        Entity.__init__(self, x, y)
        self.is_breakable = False
        self.is_walkable = False
        self.contains_power_up = False
        self.image = None
        self.rect = None
        self.rect_x, self.rect_y = None, None

    def _set_image(self, x, y, image_url):
        image = pygame.image.load(image_url)
        self.image = pygame.transform.scale(image, (int(config.SIZE), int(config.SIZE)))
        self.rect = self.image.get_rect()
        self.rect_x, self.rect_y = x, y

    def draw(self, surface):
        surface.blit(self.image, (self.rect_x * config.SIZE, self.rect_y * config.SIZE))

    def get_type(self):
        pass

class Box(Block, pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        Block.__init__(self, x, y)
        self.is_breakable = True
        self._set_image(x, y, config.TERRAIN_URL + config.BOX_NAME)
        if random.random() < config.DROP_RATE:
            self.contains_power_up = True
            self.power_up = self.generate_power_up()
        
    def generate_power_up(self):
        power_up_types = [FireUp, BombPlus, SpeedDown, FireDown, NoBomb, AutoPlant]
        
        power_up_type = random.choice(power_up_types)
        
        return power_up_type(self.rect_x, self.rect_y)


    def get_type(self):
        return "box"
    
class Wall(Block, pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        Block.__init__(self, x, y)
        self._set_image(x, y, config.TERRAIN_URL + config.WALL_NAME)

    def get_type(self):
        return "wall"
    
class Road(Block, pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        Block.__init__(self, x, y)
        self.is_walkable = True
        self._set_image(x, y, config.TERRAIN_URL + config.ROAD_NAME)
        
    def get_type(self):
        return "road"
    