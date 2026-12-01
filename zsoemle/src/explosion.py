import pygame
import time
import config
from blocks.blocks import Road
from entity import Entity

class Explosion(Entity):
    def __init__(self, x, y, map, power_ups, bombs, explosions, players, enemies, bomb_owner, range):
        Entity.__init__(self, x, y)
        self.map = map
        self.power_ups = power_ups
        self.created_power_ups = []
        self.bombs = bombs
        self.explosions = explosions
        self.players = players
        self.enemies = enemies
        self.bomb_owner = bomb_owner
        self.range = range
        self.start_time = time.time()
        self.elapsed_time = 0
        self.current_range = 1
        self.dt = 0
        self.prev_update = self.start_time
        self.spread_up_limit = 1000 # 1000 because the map will be never 1000 blocks wide
        self.spread_down_limit = 1000
        self.spread_left_limit = 1000
        self.spread_right_limit = 1000
        self.explosion_ended = False
        # print("exp: x:", self.x, "y: ", self.y)

    def bomb_chain(self, surface):
        now = time.time()
        self.elapsed_time = (now - self.prev_update)

        if self.elapsed_time >= config.EXPLOSION_SPREAD_INTERVAL and self.current_range != self.range:
            self.current_range += 1
            self.prev_update = now

        if self.range == self.current_range and self.elapsed_time >= config.EXPLOSION_TIME_AFTER_RANGE_REACHED:
            self.explosion_ended = True
            self.power_ups += self.created_power_ups
            return

        for i in range(self.current_range):
            if self.x + i >= 0 and self.x + i < config.MAP_WIDTH:
                exp_right_x = self.x + i
            else:
                exp_right_x = self.x
            
            if self.x - i >= 0 and self.x - i < config.MAP_WIDTH:
                exp_left_x = self.x - i
            else:
                exp_left_x = self.x

            if self.y + i >= 0 and self.y + i < config.MAP_HEIGHT:
                exp_down_y = self.y + i
            else:
                exp_down_y = self.y

            if self.y - i >= 0 and self.y - i < config.MAP_HEIGHT:
                exp_up_y = self.y - i
            else:
                exp_up_y = self.y

            # print("right: ", exp_right_x, "left: ", exp_left_x, "up: ", exp_up_y, "down: ", exp_down_y)

            if self.spread_down_limit >= i:  
                if not self.map[exp_down_y][self.x].get_type() == "wall":
                    self.draw(self.x, exp_down_y, surface)

            if self.spread_up_limit >= i:
                if not self.map[exp_up_y][self.x].get_type() == "wall":
                    self.draw(self.x, exp_up_y, surface)    
                    
            if self.spread_left_limit >= i:
                if not self.map[self.y][exp_left_x].get_type() == "wall":
                    self.draw(exp_left_x, self.y, surface)

            if self.spread_right_limit >= i:
                if not self.map[self.y][exp_right_x].get_type() == "wall":
                    self.draw(exp_right_x, self.y, surface)

            self.check_objects_in_explosion(self.power_ups, exp_down_y, exp_up_y, exp_right_x, exp_left_x, i)
            self.check_objects_in_explosion(self.bombs, exp_down_y, exp_up_y, exp_right_x, exp_left_x, i, True)
            self.check_objects_in_explosion(self.players, exp_down_y, exp_up_y, exp_right_x, exp_left_x, i)
            self.check_objects_in_explosion(self.enemies, exp_down_y, exp_up_y, exp_right_x, exp_left_x, i)

            self.check_blocks_in_explosion(exp_down_y, exp_up_y, exp_right_x, exp_left_x, i)

    def check_blocks_in_explosion(self, exp_down_y, exp_up_y, exp_right_x, exp_left_x, range):
        
        block = self.map[exp_up_y][self.x]
        self.check_block(block, range, self.spread_up_limit, "up")

        block = self.map[exp_down_y][self.x]
        self.check_block(block, range, self.spread_down_limit, "down")

        block = self.map[self.y][exp_right_x]
        self.check_block(block, range, self.spread_right_limit, "right")

        block = self.map[self.y][exp_left_x]
        self.check_block(block, range, self.spread_left_limit, "left")

    def check_block(self, block, range, limit, direction):
        if block.get_type() != "road" and limit >= self.current_range:
            if block.get_type() == "box":
                self.map[block.y][block.x] = Road(block.x, block.y)
                if block.contains_power_up:
                    self.created_power_ups.append(block.power_up)

            if direction == "up":
                self.spread_up_limit = range
            elif direction == "down":
                self.spread_down_limit = range
            elif direction == "left":
                self.spread_left_limit = range
            elif direction == "right":
                self.spread_right_limit = range

    def check_objects_in_explosion(self, list_of_objects, exp_down_y, exp_up_y, exp_right_x, exp_left_x, range, check_bombs = False):
        for obj in reversed(list_of_objects):
            if self.is_object_exploded(obj.x, obj.y, exp_down_y, exp_up_y, exp_right_x, exp_left_x, range):
                if check_bombs:
                    self.explosions.append(
                        Explosion(
                            obj.x, 
                            obj.y, 
                            self.map, 
                            self.power_ups, 
                            self.bombs, 
                            self.explosions, 
                            self.players, 
                            self.enemies, 
                            obj.owner, 
                            obj.range
                            )
                        )
                list_of_objects.remove(obj)

    def check_player_in_explosion(self, p_x,p_y):
        for i in range(self.current_range):
            if self.x + i >= 0 and self.x + i < config.MAP_WIDTH:
                exp_right_x = self.x + i
            else:
                exp_right_x = self.x
            
            if self.x - i >= 0 and self.x - i < config.MAP_WIDTH:
                exp_left_x = self.x - i
            else:
                exp_left_x = self.x

            if self.y + i >= 0 and self.y + i < config.MAP_HEIGHT:
                exp_down_y = self.y + i
            else:
                exp_down_y = self.y

            if self.y - i >= 0 and self.y - i < config.MAP_HEIGHT:
                exp_up_y = self.y - i
            else:
                exp_up_y = self.y
            is_dead = self.is_object_exploded(p_x,p_y,exp_down_y, exp_up_y, exp_right_x, exp_left_x, i)
            if is_dead:
                return True
        
        return False
    
    def is_object_exploded(self, obj_x, obj_y, exp_down_y, exp_up_y, exp_right_x, exp_left_x, range):
        if obj_x == exp_right_x and obj_y == self.y and range <= self.spread_right_limit:
            return True
        
        if obj_x == exp_left_x and obj_y == self.y and range <= self.spread_left_limit:
            return True
        
        if obj_x == self.x and obj_y == exp_up_y and range <= self.spread_up_limit:
            return True
        
        if obj_x == self.x and obj_y == exp_down_y and range <= self.spread_down_limit:
            return True
        
        return False

    def draw(self, x, y, surface):
        image = pygame.image.load("./src/img/explosion/explosion.png").convert_alpha()
        scaled_image = pygame.transform.scale(image, (config.SIZE, config.SIZE))
        surface.blit(scaled_image, (x * config.SIZE, y * config.SIZE))